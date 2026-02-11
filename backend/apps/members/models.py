from django.db import models
from django.conf import settings


class Member(models.Model):
    """Member profile linked to user account."""

    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    )

    STATUS_CHOICES = (
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('expired', 'Expired'),
        ('frozen', 'Frozen'),
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='member_profile',
    )
    member_id = models.CharField(max_length=20, unique=True, editable=False)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True)
    height = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True,
                                  help_text="Height in cm")
    weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True,
                                  help_text="Weight in kg")
    fitness_goal = models.TextField(blank=True)
    health_conditions = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    joined_date = models.DateField(auto_now_add=True)
    membership_expiry = models.DateField(null=True, blank=True)
    assigned_trainer = models.ForeignKey(
        'trainers.Trainer',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_members',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.member_id}"

    def save(self, *args, **kwargs):
        if not self.member_id:
            last = Member.objects.order_by('-id').first()
            next_id = (last.id + 1) if last else 1
            self.member_id = f"OFS-{next_id:05d}"
        super().save(*args, **kwargs)

    @property
    def is_membership_active(self):
        from django.utils import timezone
        if self.membership_expiry:
            return self.membership_expiry >= timezone.now().date()
        return False
