from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import WebsiteViewSet, FormViewSet

# Single router - register forms first (more specific), then websites
router = DefaultRouter()
router.register(r'forms', FormViewSet, basename='form')
router.register(r'', WebsiteViewSet, basename='website')

urlpatterns = router.urls

