from django.db import models
from django.conf import settings


class TimeSlot(models.Model):
    """Available time slots for gym sessions."""

    name = models.CharField(max_length=50)
    start_time = models.TimeField()
    end_time = models.TimeField()
    max_capacity = models.PositiveIntegerField(default=30)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['start_time']

    def __str__(self):
        return f"{self.name} ({self.start_time} - {self.end_time})"

    def get_availability(self, date):
        """Get available spots for a specific date."""
        booked = self.bookings.filter(
            date=date,
            status__in=['confirmed', 'checked_in'],
        ).count()
        return max(0, self.max_capacity - booked)


class Booking(models.Model):
    """Slot booking by a member."""

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('checked_in', 'Checked In'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('no_show', 'No Show'),
    )

    member = models.ForeignKey(
        'members.Member', on_delete=models.CASCADE, related_name='bookings'
    )
    slot = models.ForeignKey(
        TimeSlot, on_delete=models.CASCADE, related_name='bookings'
    )
    date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    trainer = models.ForeignKey(
        'trainers.Trainer',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='bookings',
    )
    check_in_time = models.DateTimeField(null=True, blank=True)
    check_out_time = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', 'slot__start_time']
        unique_together = ['member', 'slot', 'date']

    def __str__(self):
        return f"{self.member} - {self.slot} on {self.date}"
