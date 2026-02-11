from django.db import models
from django.conf import settings


class Attendance(models.Model):
    """Track member gym attendance (entry/exit)."""

    member = models.ForeignKey(
        'members.Member', on_delete=models.CASCADE, related_name='attendances'
    )
    check_in = models.DateTimeField()
    check_out = models.DateTimeField(null=True, blank=True)
    duration_minutes = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-check_in']

    def __str__(self):
        return f"{self.member} - {self.check_in.strftime('%Y-%m-%d %H:%M')}"

    def save(self, *args, **kwargs):
        if self.check_in and self.check_out:
            delta = self.check_out - self.check_in
            self.duration_minutes = int(delta.total_seconds() / 60)
        super().save(*args, **kwargs)

    @classmethod
    def get_current_occupancy(cls):
        """Get current number of members inside the gym."""
        return cls.objects.filter(
            check_out__isnull=True,
        ).count()
