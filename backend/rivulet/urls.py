"""
URL configuration for rivulet project.
"""
from django.contrib import admin
from django.urls import path, include
from leads.views import serve_embed_js

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/websites/', include('websites.urls')),
    path('api/leads/', include('leads.urls')),
    # Public embed.js endpoint at root level (as per workflow)
    path('embed.js', serve_embed_js, name='embed-js-root'),
]

