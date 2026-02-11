from rest_framework import serializers
from .models import Member
from apps.accounts.serializers import UserProfileSerializer


class MemberSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer(read_only=True)
    is_membership_active = serializers.BooleanField(read_only=True)

    class Meta:
        model = Member
        fields = [
            'id', 'user', 'member_id', 'gender', 'height', 'weight',
            'fitness_goal', 'health_conditions', 'status', 'joined_date',
            'membership_expiry', 'assigned_trainer', 'is_membership_active',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'member_id', 'joined_date', 'created_at', 'updated_at']


class MemberCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = [
            'gender', 'height', 'weight', 'fitness_goal',
            'health_conditions', 'assigned_trainer',
        ]

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class MemberListSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source='user.get_full_name', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)
    phone = serializers.CharField(source='user.phone', read_only=True)

    class Meta:
        model = Member
        fields = [
            'id', 'member_id', 'full_name', 'email', 'phone',
            'status', 'joined_date', 'membership_expiry',
        ]
