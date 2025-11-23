from rest_framework import serializers
from .models import Website, Form


class FormSerializer(serializers.ModelSerializer):
    class Meta:
        model = Form
        fields = ('id', 'form_url', 'form_selector', 'form_name', 'fields_config', 
                  'detection_method', 'is_active', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')


class WebsiteSerializer(serializers.ModelSerializer):
    forms = FormSerializer(many=True, read_only=True)
    form_count = serializers.IntegerField(source='forms.count', read_only=True)

    class Meta:
        model = Website
        fields = ('id', 'url', 'name', 'token', 'forms', 'form_count', 'created_at', 'updated_at')
        read_only_fields = ('id', 'token', 'created_at', 'updated_at')


class WebsiteListSerializer(serializers.ModelSerializer):
    form_count = serializers.IntegerField(source='forms.count', read_only=True)

    class Meta:
        model = Website
        fields = ('id', 'url', 'name', 'token', 'form_count', 'created_at', 'updated_at')

