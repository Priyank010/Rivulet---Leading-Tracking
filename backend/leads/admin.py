from django.contrib import admin
from .models import Lead, SubmissionError


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('form', 'created_at', 'source_ip')
    list_filter = ('created_at', 'form')
    search_fields = ('form__form_name', 'data')
    readonly_fields = ('created_at',)


@admin.register(SubmissionError)
class SubmissionErrorAdmin(admin.ModelAdmin):
    list_display = ('form', 'error_message', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('error_message',)
    readonly_fields = ('created_at',)

