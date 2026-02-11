from django.db import models
from django.conf import settings


class Enquiry(models.Model):
    """Enquiry from potential customers."""

    STATUS_CHOICES = (
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('follow_up', 'Follow Up'),
        ('converted', 'Converted'),
        ('lost', 'Lost'),
    )

    SOURCE_CHOICES = (
        ('website', 'Website'),
        ('walk_in', 'Walk In'),
        ('referral', 'Referral'),
        ('social_media', 'Social Media'),
        ('phone', 'Phone'),
        ('other', 'Other'),
    )

    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=15)
    message = models.TextField(blank=True)
    interested_plan = models.ForeignKey(
        'plans.MembershipPlan',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='enquiries',
    )
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default='website')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_enquiries',
    )
    converted_member = models.ForeignKey(
        'members.Member',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='source_enquiry',
    )
    notes = models.TextField(blank=True)
    follow_up_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Enquiries'

    def __str__(self):
        return f"{self.name} - {self.phone} ({self.status})"


class EnquiryFollowUp(models.Model):
    """Follow-up notes for enquiries."""

    enquiry = models.ForeignKey(
        Enquiry, on_delete=models.CASCADE, related_name='follow_ups'
    )
    notes = models.TextField()
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Follow-up for {self.enquiry.name} on {self.created_at}"
