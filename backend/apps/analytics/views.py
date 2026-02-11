from datetime import timedelta
from django.utils import timezone
from django.db.models import Count, Sum, Avg, Q, F
from django.db.models.functions import TruncHour, TruncDate, TruncMonth
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from apps.members.models import Member
from apps.attendance.models import Attendance
from apps.payments.models import Payment
from apps.bookings.models import Booking, TimeSlot
from apps.enquiries.models import Enquiry
from apps.plans.models import MemberMembership


class IsAdminUser(IsAuthenticated):
    def has_permission(self, request, view):
        return super().has_permission(request, view) and (
            request.user.role in ['admin', 'staff']
        )


class DashboardOverviewView(APIView):
    """Admin dashboard overview with key metrics."""
    permission_classes = [IsAdminUser]

    def get(self, request):
        today = timezone.now().date()
        month_start = today.replace(day=1)

        # Member stats
        total_members = Member.objects.count()
        active_members = Member.objects.filter(status='active').count()
        new_members_this_month = Member.objects.filter(
            joined_date__gte=month_start
        ).count()
        expired_members = Member.objects.filter(status='expired').count()

        # Revenue stats
        monthly_revenue = Payment.objects.filter(
            paid_at__date__gte=month_start,
            status='completed',
        ).aggregate(total=Sum('amount'))['total'] or 0

        total_revenue = Payment.objects.filter(
            status='completed',
        ).aggregate(total=Sum('amount'))['total'] or 0

        # Attendance stats
        current_occupancy = Attendance.get_current_occupancy()
        today_check_ins = Attendance.objects.filter(
            check_in__date=today
        ).count()

        # Enquiry stats
        total_enquiries = Enquiry.objects.count()
        new_enquiries = Enquiry.objects.filter(status='new').count()
        converted_enquiries = Enquiry.objects.filter(status='converted').count()
        conversion_rate = (
            round((converted_enquiries / total_enquiries) * 100, 1)
            if total_enquiries > 0 else 0
        )

        # Today's bookings
        today_bookings = Booking.objects.filter(date=today).count()

        data = {
            'members': {
                'total': total_members,
                'active': active_members,
                'new_this_month': new_members_this_month,
                'expired': expired_members,
            },
            'revenue': {
                'monthly': float(monthly_revenue),
                'total': float(total_revenue),
            },
            'attendance': {
                'current_occupancy': current_occupancy,
                'today_check_ins': today_check_ins,
            },
            'enquiries': {
                'total': total_enquiries,
                'new': new_enquiries,
                'converted': converted_enquiries,
                'conversion_rate': conversion_rate,
            },
            'bookings': {
                'today': today_bookings,
            },
        }
        return Response(data)


class GymTrafficAnalysisView(APIView):
    """Gym traffic analysis - hourly and daily patterns."""
    permission_classes = [IsAdminUser]

    def get(self, request):
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now() - timedelta(days=days)

        # Hourly traffic pattern
        hourly_traffic = (
            Attendance.objects.filter(check_in__gte=start_date)
            .annotate(hour=TruncHour('check_in'))
            .values('hour')
            .annotate(count=Count('id'))
            .order_by('hour')
        )

        # Daily traffic
        daily_traffic = (
            Attendance.objects.filter(check_in__gte=start_date)
            .annotate(date=TruncDate('check_in'))
            .values('date')
            .annotate(count=Count('id'))
            .order_by('date')
        )

        # Average session duration
        avg_duration = Attendance.objects.filter(
            check_in__gte=start_date,
            duration_minutes__isnull=False,
        ).aggregate(avg=Avg('duration_minutes'))['avg'] or 0

        data = {
            'hourly_traffic': list(hourly_traffic),
            'daily_traffic': list(daily_traffic),
            'avg_session_duration_minutes': round(avg_duration, 1),
        }
        return Response(data)


class PeakHoursAnalyticsView(APIView):
    """Peak hours analysis."""
    permission_classes = [IsAdminUser]

    def get(self, request):
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now() - timedelta(days=days)

        # Group check-ins by hour of day
        peak_hours = (
            Attendance.objects.filter(check_in__gte=start_date)
            .extra({'hour': "EXTRACT(HOUR FROM check_in)"})
            .values('hour')
            .annotate(count=Count('id'))
            .order_by('-count')
        )

        # Group by day of week
        peak_days = (
            Attendance.objects.filter(check_in__gte=start_date)
            .extra({'day': "EXTRACT(DOW FROM check_in)"})
            .values('day')
            .annotate(count=Count('id'))
            .order_by('-count')
        )

        data = {
            'peak_hours': list(peak_hours),
            'peak_days': list(peak_days),
        }
        return Response(data)


class RevenueReportsView(APIView):
    """Revenue reports and analysis."""
    permission_classes = [IsAdminUser]

    def get(self, request):
        months = int(request.query_params.get('months', 12))
        start_date = timezone.now() - timedelta(days=months * 30)

        # Monthly revenue trend
        monthly_revenue = (
            Payment.objects.filter(
                paid_at__gte=start_date,
                status='completed',
            )
            .annotate(month=TruncMonth('paid_at'))
            .values('month')
            .annotate(
                total=Sum('amount'),
                count=Count('id'),
            )
            .order_by('month')
        )

        # Revenue by payment type
        revenue_by_type = (
            Payment.objects.filter(status='completed')
            .values('payment_type')
            .annotate(total=Sum('amount'), count=Count('id'))
            .order_by('-total')
        )

        # Revenue by payment method
        revenue_by_method = (
            Payment.objects.filter(status='completed')
            .values('payment_method')
            .annotate(total=Sum('amount'), count=Count('id'))
            .order_by('-total')
        )

        data = {
            'monthly_revenue': list(monthly_revenue),
            'revenue_by_type': list(revenue_by_type),
            'revenue_by_method': list(revenue_by_method),
        }
        return Response(data)


class SlotUtilizationView(APIView):
    """Time slot utilization analysis."""
    permission_classes = [IsAdminUser]

    def get(self, request):
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now().date() - timedelta(days=days)

        slots = TimeSlot.objects.filter(is_active=True)
        utilization = []

        for slot in slots:
            total_bookings = Booking.objects.filter(
                slot=slot,
                date__gte=start_date,
                status__in=['confirmed', 'checked_in', 'completed'],
            ).count()
            max_possible = slot.max_capacity * days
            util_percent = round((total_bookings / max_possible) * 100, 1) if max_possible > 0 else 0

            utilization.append({
                'slot_id': slot.id,
                'slot_name': slot.name,
                'start_time': slot.start_time.strftime('%H:%M'),
                'end_time': slot.end_time.strftime('%H:%M'),
                'total_bookings': total_bookings,
                'max_capacity': slot.max_capacity,
                'utilization_percent': util_percent,
            })

        return Response(utilization)


class EnquiryConversionView(APIView):
    """Enquiry conversion tracking."""
    permission_classes = [IsAdminUser]

    def get(self, request):
        months = int(request.query_params.get('months', 6))
        start_date = timezone.now() - timedelta(days=months * 30)

        # Conversion by source
        by_source = (
            Enquiry.objects.filter(created_at__gte=start_date)
            .values('source')
            .annotate(
                total=Count('id'),
                converted=Count('id', filter=Q(status='converted')),
            )
            .annotate(
                rate=100.0 * F('converted') / F('total'),
            )
            .order_by('-rate')
        )

        # Monthly conversion trend
        monthly_trend = (
            Enquiry.objects.filter(created_at__gte=start_date)
            .annotate(month=TruncMonth('created_at'))
            .values('month')
            .annotate(
                total=Count('id'),
                converted=Count('id', filter=Q(status='converted')),
            )
            .order_by('month')
        )

        # Overall stats
        total = Enquiry.objects.filter(created_at__gte=start_date).count()
        converted = Enquiry.objects.filter(
            created_at__gte=start_date, status='converted'
        ).count()

        data = {
            'by_source': list(by_source),
            'monthly_trend': list(monthly_trend),
            'overall': {
                'total': total,
                'converted': converted,
                'rate': round((converted / total) * 100, 1) if total > 0 else 0,
            },
        }
        return Response(data)
