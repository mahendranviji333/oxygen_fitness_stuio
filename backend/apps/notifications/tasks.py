"""
Celery tasks for notifications - renewal reminders, etc.
"""
from datetime import timedelta
from django.utils import timezone


def send_renewal_reminders():
    """Send membership renewal reminders to members whose membership expires soon."""
    from apps.members.models import Member
    from apps.notifications.models import Notification

    # Remind members whose membership expires in 7 days
    reminder_date = timezone.now().date() + timedelta(days=7)

    expiring_members = Member.objects.filter(
        membership_expiry=reminder_date,
        status='active',
    )

    for member in expiring_members:
        Notification.objects.create(
            user=member.user,
            notification_type='renewal_reminder',
            title='Membership Renewal Reminder',
            message=(
                f'Hi {member.user.first_name}, your membership expires on '
                f'{member.membership_expiry}. Please renew to continue '
                f'enjoying our facilities!'
            ),
        )

    # Remind members whose membership expires in 3 days
    reminder_date_3 = timezone.now().date() + timedelta(days=3)
    expiring_soon = Member.objects.filter(
        membership_expiry=reminder_date_3,
        status='active',
    )

    for member in expiring_soon:
        Notification.objects.create(
            user=member.user,
            notification_type='renewal_reminder',
            title='Urgent: Membership Expiring Soon!',
            message=(
                f'Hi {member.user.first_name}, your membership expires in 3 days '
                f'on {member.membership_expiry}. Renew now to avoid interruption!'
            ),
        )
