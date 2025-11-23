from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from .models import Website, Form
from .serializers import WebsiteSerializer, WebsiteListSerializer, FormSerializer


class WebsiteViewSet(viewsets.ModelViewSet):
    """ViewSet for managing websites"""
    permission_classes = [IsAuthenticated]
    serializer_class = WebsiteSerializer

    def get_queryset(self):
        return Website.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.action == 'list':
            return WebsiteListSerializer
        return WebsiteSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def detect_forms(self, request, pk=None):
        """Automatically detect forms on a website"""
        website = self.get_object()
        url = website.url

        try:
            # Fetch the webpage with better headers to avoid blocking
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1',
                'Sec-Fetch-Dest': 'document',
                'Sec-Fetch-Mode': 'navigate',
                'Sec-Fetch-Site': 'none',
            }
            response = requests.get(url, headers=headers, timeout=15, allow_redirects=True)
            
            # Handle 403 and other errors gracefully
            if response.status_code == 403:
                return Response(
                    {'error': f'Website blocked the request (403 Forbidden). The website {url} may require authentication or block automated access. Try using manual form registration instead.'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            response.raise_for_status()

            # Parse HTML
            soup = BeautifulSoup(response.text, 'html.parser')
            forms = soup.find_all('form')

            detected_forms = []
            for idx, form in enumerate(forms):
                # Extract form fields
                fields = []
                for input_field in form.find_all(['input', 'select', 'textarea']):
                    field_type = input_field.get('type', 'text')
                    if field_type in ['submit', 'button', 'hidden']:
                        continue
                    
                    field_name = input_field.get('name') or input_field.get('id', '')
                    if not field_name:
                        continue

                    fields.append({
                        'name': field_name,
                        'type': field_type,
                        'label': self._get_field_label(input_field),
                        'required': input_field.has_attr('required'),
                    })

                if fields:  # Only save forms with fields
                    form_action = form.get('action', '')
                    form_url = urljoin(url, form_action) if form_action else url
                    
                    form_obj, created = Form.objects.get_or_create(
                        website=website,
                        form_url=form_url,
                        defaults={
                            'form_selector': f'form:nth-of-type({idx + 1})',
                            'form_name': form.get('name') or form.get('id') or f'Form {idx + 1}',
                            'fields_config': {'fields': fields},
                            'detection_method': 'auto',
                        }
                    )
                    detected_forms.append(FormSerializer(form_obj).data)

            return Response({
                'message': f'Detected {len(detected_forms)} forms',
                'forms': detected_forms
            }, status=status.HTTP_200_OK)

        except requests.exceptions.HTTPError as e:
            status_code = e.response.status_code if hasattr(e, 'response') else None
            if status_code == 403:
                return Response(
                    {'error': f'Website blocked the request (403 Forbidden). The website may require authentication or block automated access. Please use manual form registration instead.'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            elif status_code == 404:
                return Response(
                    {'error': f'Website not found (404). Please check the URL: {url}'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            else:
                return Response(
                    {'error': f'HTTP Error {status_code}: {str(e)}'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except requests.exceptions.Timeout:
            return Response(
                {'error': 'Request timed out. The website took too long to respond. Please try again or use manual form registration.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        except requests.exceptions.ConnectionError:
            return Response(
                {'error': 'Connection error. Could not reach the website. Please check the URL and your internet connection.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        except requests.RequestException as e:
            return Response(
                {'error': f'Failed to fetch website: {str(e)}. The website may block automated requests. Try using manual form registration instead.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
                {'error': f'Error detecting forms: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    @action(detail=True, methods=['post'])
    def add_form_manual(self, request, pk=None):
        """Manually add a form by URL"""
        website = self.get_object()
        form_url = request.data.get('form_url')
        form_name = request.data.get('form_name', '')

        if not form_url:
            return Response(
                {'error': 'form_url is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # Fetch the form page
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(form_url, headers=headers, timeout=10)
            response.raise_for_status()

            # Parse HTML to extract form fields
            soup = BeautifulSoup(response.text, 'html.parser')
            form = soup.find('form')

            if not form:
                return Response(
                    {'error': 'No form found on the provided URL'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            fields = []
            for input_field in form.find_all(['input', 'select', 'textarea']):
                field_type = input_field.get('type', 'text')
                if field_type in ['submit', 'button', 'hidden']:
                    continue
                
                field_name = input_field.get('name') or input_field.get('id', '')
                if not field_name:
                    continue

                fields.append({
                    'name': field_name,
                    'type': field_type,
                    'label': self._get_field_label(input_field),
                    'required': input_field.has_attr('required'),
                })

            form_obj = Form.objects.create(
                website=website,
                form_url=form_url,
                form_name=form_name or form.get('name') or form.get('id') or 'Manual Form',
                fields_config={'fields': fields},
                detection_method='manual',
            )

            return Response(FormSerializer(form_obj).data, status=status.HTTP_201_CREATED)

        except requests.exceptions.HTTPError as e:
            status_code = e.response.status_code if hasattr(e, 'response') else None
            if status_code == 403:
                return Response(
                    {'error': f'Website blocked the request (403 Forbidden). Please check if the URL requires authentication or try accessing it in a browser first.'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            elif status_code == 404:
                return Response(
                    {'error': f'Form page not found (404). Please check the URL: {form_url}'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            else:
                return Response(
                    {'error': f'HTTP Error {status_code}: {str(e)}'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except requests.exceptions.Timeout:
            return Response(
                {'error': 'Request timed out. The website took too long to respond.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        except requests.exceptions.ConnectionError:
            return Response(
                {'error': 'Connection error. Could not reach the website. Please check the URL and your internet connection.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        except requests.RequestException as e:
            return Response(
                {'error': f'Failed to fetch form: {str(e)}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
                {'error': f'Error adding form: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def _get_field_label(self, field):
        """Extract label for a form field"""
        # Try to find associated label
        field_id = field.get('id')
        if field_id:
            label = field.find_previous('label', {'for': field_id})
            if label:
                return label.get_text(strip=True)
        
        # Try parent label
        parent_label = field.find_parent('label')
        if parent_label:
            return parent_label.get_text(strip=True)
        
        # Try placeholder or name
        return field.get('placeholder') or field.get('name', '')


class FormViewSet(viewsets.ModelViewSet):
    """ViewSet for managing forms"""
    permission_classes = [IsAuthenticated]
    serializer_class = FormSerializer

    def get_queryset(self):
        website_id = self.request.query_params.get('website_id')
        queryset = Form.objects.filter(website__user=self.request.user)
        if website_id:
            queryset = queryset.filter(website_id=website_id)
        return queryset

    @action(detail=True, methods=['post'])
    def toggle_active(self, request, pk=None):
        """Toggle form active status"""
        form = self.get_object()
        form.is_active = not form.is_active
        form.save()
        return Response(FormSerializer(form).data)

