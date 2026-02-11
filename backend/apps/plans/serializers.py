from rest_framework import serializers
from .models import MembershipPlan, MemberMembership


class MembershipPlanSerializer(serializers.ModelSerializer):
    effective_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    discount_percent = serializers.IntegerField(read_only=True)

    class Meta:
        model = MembershipPlan
        fields = [
            'id', 'name', 'slug', 'description', 'duration_type',
            'duration_days', 'price', 'discount_price', 'effective_price',
            'discount_percent', 'features', 'includes_trainer',
            'max_freeze_days', 'is_active', 'is_featured', 'sort_order',
        ]


class MemberMembershipSerializer(serializers.ModelSerializer):
    plan_name = serializers.CharField(source='plan.name', read_only=True)

    class Meta:
        model = MemberMembership
        fields = [
            'id', 'member', 'plan', 'plan_name', 'start_date', 'end_date',
            'status', 'amount_paid', 'frozen_until', 'notes', 'created_at',
        ]
        read_only_fields = ['id', 'created_at']


class MemberMembershipCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = MemberMembership
        fields = ['plan', 'start_date', 'amount_paid', 'notes']

    def create(self, validated_data):
        plan = validated_data['plan']
        from datetime import timedelta
        validated_data['end_date'] = (
            validated_data['start_date'] + timedelta(days=plan.duration_days)
        )
        return super().create(validated_data)
