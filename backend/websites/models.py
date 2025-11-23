from django.db import models
from accounts.models import User
import secrets


class Website(models.Model):
    """Website model for tracking external websites"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='websites')
    url = models.URLField(max_length=500)
    name = models.CharField(max_length=200, blank=True)
    token = models.CharField(max_length=32, unique=True, db_index=True, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['user', 'url']

    def save(self, *args, **kwargs):
        """Generate unique token if not set"""
        if not self.token:
            self.token = self.generate_unique_token()
        super().save(*args, **kwargs)

    def generate_unique_token(self):
        """Generate a unique token for the website"""
        while True:
            token = secrets.token_urlsafe(24).replace('-', '').replace('_', '')[:24]
            if not Website.objects.filter(token=token).exists():
                return token

    def __str__(self):
        return f"{self.name or self.url} - {self.user.email}"


class Form(models.Model):
    """Form model for tracking forms on websites"""
    website = models.ForeignKey(Website, on_delete=models.CASCADE, related_name='forms')
    form_url = models.URLField(max_length=500)
    form_selector = models.CharField(max_length=500, blank=True)  # CSS selector or form identifier
    form_name = models.CharField(max_length=200, blank=True)
    fields_config = models.JSONField(default=dict)  # Store detected fields configuration
    detection_method = models.CharField(
        max_length=20,
        choices=[('auto', 'Automatic'), ('manual', 'Manual')],
        default='auto'
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.form_name or self.form_url} - {self.website.name}"

