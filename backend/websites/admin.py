from django.contrib import admin
from .models import Website, Form


@admin.register(Website)
class WebsiteAdmin(admin.ModelAdmin):
    list_display = ('name', 'url', 'user', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'url', 'user__email')


@admin.register(Form)
class FormAdmin(admin.ModelAdmin):
    list_display = ('form_name', 'website', 'detection_method', 'is_active', 'created_at')
    list_filter = ('detection_method', 'is_active', 'created_at')
    search_fields = ('form_name', 'form_url', 'website__name')

