from django.db import models
from websites.models import Form
from accounts.models import User


class Lead(models.Model):
    """Lead model for storing form submissions"""
    form = models.ForeignKey(Form, on_delete=models.CASCADE, related_name='leads')
    data = models.JSONField(default=dict)  # Store all form field data
    source_ip = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    referer = models.URLField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['form']),
        ]

    def __str__(self):
        return f"Lead from {self.form.form_name} - {self.created_at}"


class SubmissionError(models.Model):
    """Model for tracking failed form submissions"""
    form = models.ForeignKey(Form, on_delete=models.CASCADE, related_name='errors', null=True, blank=True)
    error_message = models.TextField()
    submission_data = models.JSONField(default=dict, null=True, blank=True)
    source_ip = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Error at {self.created_at}: {self.error_message[:50]}"

