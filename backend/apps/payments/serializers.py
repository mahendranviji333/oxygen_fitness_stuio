from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    member_name = serializers.CharField(source='member.user.get_full_name', read_only=True)

    class Meta:
        model = Payment
        fields = [
            'id', 'member', 'member_name', 'membership', 'payment_type',
            'amount', 'payment_method', 'status', 'transaction_id',
            'receipt_number', 'description', 'paid_at', 'created_at',
        ]
        read_only_fields = ['id', 'receipt_number', 'created_at']


class PaymentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = [
            'member', 'membership', 'payment_type', 'amount',
            'payment_method', 'transaction_id', 'description',
        ]
