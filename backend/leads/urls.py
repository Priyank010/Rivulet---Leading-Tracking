from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LeadViewSet, SubmissionErrorViewSet, capture_lead, capture_lead_by_token, get_embed_script, serve_embed_js

router = DefaultRouter()
router.register(r'', LeadViewSet, basename='lead')
router.register(r'errors', SubmissionErrorViewSet, basename='error')

urlpatterns = [
    path('', include(router.urls)),
    path('capture/', capture_lead, name='capture-lead'),
    path('submit/<str:token>/', capture_lead_by_token, name='capture-lead-by-token'),
    path('embed/<int:form_id>/', get_embed_script, name='embed-script'),
    path('embed.js', serve_embed_js, name='embed-js'),
]

# Also make embed.js available at root level
embed_urlpatterns = [
    path('embed.js', serve_embed_js, name='embed-js-root'),
]

