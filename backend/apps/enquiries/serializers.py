from rest_framework import serializers
from .models import Enquiry, EnquiryFollowUp


class EnquiryFollowUpSerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.get_full_name', read_only=True)

    class Meta:
        model = EnquiryFollowUp
        fields = ['id', 'notes', 'created_by', 'created_by_name', 'created_at']
        read_only_fields = ['id', 'created_by', 'created_at']


class EnquirySerializer(serializers.ModelSerializer):
    follow_ups = EnquiryFollowUpSerializer(many=True, read_only=True)
    interested_plan_name = serializers.CharField(
        source='interested_plan.name', read_only=True, default=''
    )

    class Meta:
        model = Enquiry
        fields = [
            'id', 'name', 'email', 'phone', 'message', 'interested_plan',
            'interested_plan_name', 'source', 'status', 'assigned_to',
            'converted_member', 'notes', 'follow_up_date', 'follow_ups',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class EnquiryCreateSerializer(serializers.ModelSerializer):
    """Public enquiry form serializer."""

    class Meta:
        model = Enquiry
        fields = ['name', 'email', 'phone', 'message', 'interested_plan', 'source']
