from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.utils import timezone
from django.db.models import Count, Q
from django.db.models.functions import TruncDate, TruncWeek
from django.http import HttpResponse
from datetime import timedelta
from .models import Lead, SubmissionError
from .serializers import LeadSerializer, SubmissionErrorSerializer
from websites.models import Website, Form


class LeadViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for viewing leads"""
    permission_classes = [IsAuthenticated]
    serializer_class = LeadSerializer

    def get_queryset(self):
        queryset = Lead.objects.filter(form__website__user=self.request.user)
        
        # Filter by form
        form_id = self.request.query_params.get('form_id')
        if form_id:
            queryset = queryset.filter(form_id=form_id)
        
        # Filter by date range
        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')
        if start_date:
            queryset = queryset.filter(created_at__gte=start_date)
        if end_date:
            queryset = queryset.filter(created_at__lte=end_date)
        
        return queryset

    @action(detail=False, methods=['get'])
    def analytics(self, request):
        """Get analytics data for leads"""
        user = request.user
        
        # Total leads per form
        forms = Form.objects.filter(website__user=user)
        leads_per_form = forms.annotate(
            lead_count=Count('leads')
        ).values('id', 'form_name', 'lead_count')
        
        # Leads per day (last 30 days)
        thirty_days_ago = timezone.now() - timedelta(days=30)
        leads_per_day = Lead.objects.filter(
            form__website__user=user,
            created_at__gte=thirty_days_ago
        ).annotate(
            day=TruncDate('created_at')
        ).values('day').annotate(
            count=Count('id')
        ).order_by('day')
        
        # Leads per week (last 12 weeks)
        twelve_weeks_ago = timezone.now() - timedelta(weeks=12)
        leads_per_week_queryset = Lead.objects.filter(
            form__website__user=user,
            created_at__gte=twelve_weeks_ago
        ).annotate(
            week=TruncWeek('created_at')
        ).values('week').annotate(
            count=Count('id')
        ).order_by('week')
        
        # Format week as YYYY-WW string
        leads_per_week = []
        for item in leads_per_week_queryset:
            if item['week']:
                week_date = item['week']
                year, week_num, _ = week_date.isocalendar()
                leads_per_week.append({
                    'week': f"{year}-W{week_num:02d}",
                    'count': item['count']
                })
        
        # Total leads
        total_leads = Lead.objects.filter(form__website__user=user).count()
        
        # Today's leads
        today_leads = Lead.objects.filter(
            form__website__user=user,
            created_at__date=timezone.now().date()
        ).count()
        
        # Top field values (example: email field)
        email_leads = Lead.objects.filter(
            form__website__user=user
        ).values_list('data', flat=True)
        
        return Response({
            'total_leads': total_leads,
            'today_leads': today_leads,
            'leads_per_form': list(leads_per_form),
            'leads_per_day': list(leads_per_day),
            'leads_per_week': list(leads_per_week),
        })


@api_view(['POST'])
@permission_classes([AllowAny])
def capture_lead_by_token(request, token):
    """Capture lead using website token (token-based workflow)"""
    import logging
    logger = logging.getLogger(__name__)
    
    try:
        # Find website by token
        website = Website.objects.get(token=token)
        logger.info(f"Website found: {website.name or website.url}")
        
        # Get all active forms for this website
        forms = Form.objects.filter(website=website, is_active=True)
        
        # Extract form data
        form_data = dict(request.data)
        logger.info(f"Form data received: {form_data}")
        
        # Try to match form by URL or use the first active form
        referer = request.META.get('HTTP_REFERER', '')
        form = None
        
        if forms.exists():
            if referer:
                # Try to find form matching the referer URL
                for f in forms:
                    if f.form_url in referer or referer in f.form_url:
                        form = f
                        break
            
            # If no match, use the first active form
            if not form:
                form = forms.first()
        else:
            # No forms registered - create a default form automatically
            logger.info("No forms found, creating default form")
            form = Form.objects.create(
                website=website,
                form_url=referer or website.url,
                form_name='Auto-captured Form',
                fields_config={'fields': []},
                detection_method='auto',
                is_active=True
            )
            logger.info(f"Created default form: {form.id}")
        
        # Get request metadata
        source_ip = request.META.get('REMOTE_ADDR')
        user_agent = request.META.get('HTTP_USER_AGENT', '')
        
        logger.info(f"Creating lead for form: {form.id}, website: {website.id}")
        
        # Create lead
        lead = Lead.objects.create(
            form=form,
            data=form_data,
            source_ip=source_ip,
            user_agent=user_agent,
            referer=referer
        )
        
        logger.info(f"Lead created successfully: {lead.id}")
        
        return Response({
            'success': True,
            'message': 'Lead captured successfully',
            'lead_id': lead.id
        }, status=status.HTTP_201_CREATED)
        
    except Website.DoesNotExist:
        SubmissionError.objects.create(
            error_message=f'Website with token {token} not found',
            submission_data=request.data,
            source_ip=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
        )
        return Response(
            {'error': 'Invalid token'},
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        SubmissionError.objects.create(
            error_message=str(e),
            submission_data=request.data,
            source_ip=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
        )
        return Response(
            {'error': 'Failed to capture lead'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST'])
@permission_classes([AllowAny])
def capture_lead(request):
    """Capture lead from external form submission (webhook/form action)"""
    form_id = request.data.get('form_id')
    form_token = request.data.get('form_token')  # Optional security token
    
    if not form_id:
        return Response(
            {'error': 'form_id is required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        form = Form.objects.get(id=form_id, is_active=True)
        
        # Extract form data (exclude form_id and form_token)
        form_data = {k: v for k, v in request.data.items() 
                    if k not in ['form_id', 'form_token']}
        
        # Get request metadata
        source_ip = request.META.get('REMOTE_ADDR')
        user_agent = request.META.get('HTTP_USER_AGENT', '')
        referer = request.META.get('HTTP_REFERER', '')
        
        # Create lead
        lead = Lead.objects.create(
            form=form,
            data=form_data,
            source_ip=source_ip,
            user_agent=user_agent,
            referer=referer
        )
        
        return Response({
            'success': True,
            'message': 'Lead captured successfully',
            'lead_id': lead.id
        }, status=status.HTTP_201_CREATED)
        
    except Form.DoesNotExist:
        SubmissionError.objects.create(
            error_message=f'Form with id {form_id} not found or inactive',
            submission_data=request.data,
            source_ip=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
        )
        return Response(
            {'error': 'Form not found or inactive'},
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        SubmissionError.objects.create(
            form_id=form_id if form_id else None,
            error_message=str(e),
            submission_data=request.data,
            source_ip=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
        )
        return Response(
            {'error': 'Failed to capture lead'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
@permission_classes([AllowAny])
def serve_embed_js(request):
    """Serve the embed.js file based on token from data-token attribute"""
    token = request.GET.get('token') or request.GET.get('data-token')
    
    if not token:
        return HttpResponse(
            "console.error('Rivulet: Token is required. Use: <script src=\".../embed.js?token=YOUR_TOKEN\"></script>');",
            content_type='application/javascript',
            status=400
        )
    
    base_url = request.build_absolute_uri('/api/leads/').rstrip('/')
    
    js_code = f"""
(function() {{
    'use strict';
    
    const token = '{token}';
    const apiUrl = '{base_url}/submit/' + token + '/';
    
    console.log('Rivulet: Script loaded with token:', token);
    
    // Wait for DOM to be ready
    if (document.readyState === 'loading') {{
        document.addEventListener('DOMContentLoaded', initTracking);
    }} else {{
        initTracking();
    }}
    
    function initTracking() {{
        // Find all forms on the page
        const forms = document.querySelectorAll('form');
        
        if (forms.length === 0) {{
            console.warn('Rivulet: No forms found on this page');
            return;
        }}
        
        console.log('Rivulet: Found ' + forms.length + ' form(s) on this page');
        
        forms.forEach(function(form, index) {{
            console.log('Rivulet: Attaching listener to form ' + (index + 1));
            
            form.addEventListener('submit', function(e) {{
                console.log('Rivulet: Form submission detected');
                
                // Collect form data
                const formData = new FormData(form);
                const data = {{}};
                
                formData.forEach(function(value, key) {{
                    // Skip submit buttons and empty keys
                    if (key && key.toLowerCase() !== 'submit') {{
                        data[key] = value;
                    }}
                }});
                
                console.log('Rivulet: Sending data to:', apiUrl);
                console.log('Rivulet: Form data:', data);
                
                // Send to API asynchronously (don't block form submission)
                fetch(apiUrl, {{
                    method: 'POST',
                    headers: {{
                        'Content-Type': 'application/json',
                    }},
                    body: JSON.stringify(data),
                    keepalive: true  // Ensure request completes even if page unloads
                }})
                .then(function(response) {{
                    console.log('Rivulet: Response status:', response.status);
                    if (!response.ok) {{
                        return response.json().then(function(err) {{
                            throw new Error(err.error || 'Request failed');
                        }});
                    }}
                    return response.json();
                }})
                .then(function(result) {{
                    if (result.success) {{
                        console.log('Rivulet: Lead captured successfully!', result);
                    }} else {{
                        console.warn('Rivulet: Failed to capture lead:', result.error);
                    }}
                }})
                .catch(function(error) {{
                    console.error('Rivulet: Error capturing lead:', error);
                    console.error('Rivulet: Error details:', error.message);
                }});
            }}, true);  // Use capture phase to run before other handlers
        }});
        
        console.log('Rivulet: Tracking initialized for ' + forms.length + ' form(s)');
    }}
}})();
"""
    
    return HttpResponse(js_code, content_type='application/javascript')


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_embed_script(request, form_id):
    """Get embeddable JavaScript snippet for a website (token-based)"""
    try:
        form = Form.objects.get(id=form_id, website__user=request.user)
        website = form.website
        
        # Generate token-based embed snippet (using root-level embed.js)
        base_url = request.build_absolute_uri('/').rstrip('/')
        snippet = f'<script src="{base_url}/embed.js?token={website.token}"></script>'
        
        return Response({
            'website_id': website.id,
            'website_name': website.name or website.url,
            'token': website.token,
            'snippet': snippet,
            'instructions': 'Add this script to the <head> section of your website pages'
        })
        
    except Form.DoesNotExist:
        return Response(
            {'error': 'Form not found'},
            status=status.HTTP_404_NOT_FOUND
        )


class SubmissionErrorViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for viewing submission errors"""
    permission_classes = [IsAuthenticated]
    serializer_class = SubmissionErrorSerializer

    def get_queryset(self):
        return SubmissionError.objects.filter(
            form__website__user=self.request.user
        )

