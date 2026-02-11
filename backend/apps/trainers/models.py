from django.db import models
from django.conf import settings


class Trainer(models.Model):
    """Trainer profile."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='trainer_profile',
    )
    specialization = models.CharField(max_length=200)
    experience_years = models.PositiveIntegerField(default=0)
    certification = models.TextField(blank=True)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='trainers/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    hourly_rate = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-rating', 'user__first_name']

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.specialization}"

    @property
    def total_members(self):
        return self.assigned_members.count()


class TrainerSchedule(models.Model):
    """Trainer availability schedule."""

    DAY_CHOICES = (
        (0, 'Monday'),
        (1, 'Tuesday'),
        (2, 'Wednesday'),
        (3, 'Thursday'),
        (4, 'Friday'),
        (5, 'Saturday'),
        (6, 'Sunday'),
    )

    trainer = models.ForeignKey(
        Trainer, on_delete=models.CASCADE, related_name='schedules'
    )
    day_of_week = models.IntegerField(choices=DAY_CHOICES)
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_available = models.BooleanField(default=True)

    class Meta:
        ordering = ['day_of_week', 'start_time']
        unique_together = ['trainer', 'day_of_week', 'start_time']

    def __str__(self):
        return f"{self.trainer} - {self.get_day_of_week_display()} {self.start_time}-{self.end_time}"
