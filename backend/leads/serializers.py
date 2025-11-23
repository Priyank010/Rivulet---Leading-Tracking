from rest_framework import serializers
from .models import Lead, SubmissionError
from websites.serializers import FormSerializer


class LeadSerializer(serializers.ModelSerializer):
    form = FormSerializer(read_only=True)
    form_id = serializers.IntegerField(write_only=True, required=False)

    class Meta:
        model = Lead
        fields = ('id', 'form', 'form_id', 'data', 'source_ip', 'user_agent', 
                  'referer', 'created_at')
        read_only_fields = ('id', 'created_at')


class SubmissionErrorSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubmissionError
        fields = ('id', 'form', 'error_message', 'submission_data', 
                  'source_ip', 'user_agent', 'created_at')
        read_only_fields = ('id', 'created_at')

