from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['receipt_number', 'member', 'payment_type', 'amount', 'payment_method', 'status', 'paid_at']
    list_filter = ['status', 'payment_type', 'payment_method']
    search_fields = ['receipt_number', 'member__member_id', 'transaction_id']
    raw_id_fields = ['member', 'membership']
