from django.db import models


class Payment(models.Model):
    """Payment records for members."""

    PAYMENT_METHOD_CHOICES = (
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('upi', 'UPI'),
        ('net_banking', 'Net Banking'),
        ('wallet', 'Wallet'),
    )

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    )

    PAYMENT_TYPE_CHOICES = (
        ('membership', 'Membership'),
        ('personal_training', 'Personal Training'),
        ('supplement', 'Supplement'),
        ('other', 'Other'),
    )

    member = models.ForeignKey(
        'members.Member', on_delete=models.CASCADE, related_name='payments'
    )
    membership = models.ForeignKey(
        'plans.MemberMembership',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='payments',
    )
    payment_type = models.CharField(max_length=20, choices=PAYMENT_TYPE_CHOICES, default='membership')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    transaction_id = models.CharField(max_length=100, blank=True)
    receipt_number = models.CharField(max_length=50, unique=True, editable=False)
    description = models.TextField(blank=True)
    paid_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.receipt_number} - ₹{self.amount} ({self.status})"

    def save(self, *args, **kwargs):
        if not self.receipt_number:
            last = Payment.objects.order_by('-id').first()
            next_id = (last.id + 1) if last else 1
            self.receipt_number = f"RCP-{next_id:06d}"
        super().save(*args, **kwargs)
