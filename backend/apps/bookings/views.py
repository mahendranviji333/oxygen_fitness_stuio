from datetime import date as date_type
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone

from .models import TimeSlot, Booking
from .serializers import (
    TimeSlotSerializer,
    TimeSlotAvailabilitySerializer,
    BookingSerializer,
    BookingCreateSerializer,
)


class TimeSlotViewSet(viewsets.ModelViewSet):
    """ViewSet for time slot management."""
    queryset = TimeSlot.objects.filter(is_active=True)
    serializer_class = TimeSlotSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve', 'availability']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def availability(self, request):
        """Get available slots for a specific date."""
        date_str = request.query_params.get('date')
        if not date_str:
            date_obj = timezone.now().date()
        else:
            try:
                date_obj = date_type.fromisoformat(date_str)
            except ValueError:
                return Response(
                    {"error": "Invalid date format. Use YYYY-MM-DD."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

        slots = self.queryset.filter(is_active=True)
        serializer = TimeSlotAvailabilitySerializer(
            slots, many=True, context={'date': date_obj}
        )
        return Response(serializer.data)


class BookingViewSet(viewsets.ModelViewSet):
    """ViewSet for booking operations."""
    queryset = Booking.objects.select_related('slot', 'member__user', 'trainer').all()
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['status', 'date', 'slot']

    def get_serializer_class(self):
        if self.action == 'create':
            return BookingCreateSerializer
        return BookingSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_admin or user.role == 'staff':
            return self.queryset
        if hasattr(user, 'member_profile'):
            return self.queryset.filter(member=user.member_profile)
        return self.queryset.none()

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Cancel a booking."""
        booking = self.get_object()
        if booking.status in ['cancelled', 'completed']:
            return Response(
                {"error": "Cannot cancel this booking."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        booking.status = 'cancelled'
        booking.save()
        return Response({"message": "Booking cancelled successfully."})

    @action(detail=True, methods=['post'])
    def check_in(self, request, pk=None):
        """Check in for a booking."""
        booking = self.get_object()
        if booking.status != 'confirmed':
            return Response(
                {"error": "Only confirmed bookings can be checked in."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        booking.status = 'checked_in'
        booking.check_in_time = timezone.now()
        booking.save()
        return Response({"message": "Checked in successfully."})

    @action(detail=True, methods=['post'])
    def check_out(self, request, pk=None):
        """Check out from a booking."""
        booking = self.get_object()
        if booking.status != 'checked_in':
            return Response(
                {"error": "Only checked-in bookings can be checked out."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        booking.status = 'completed'
        booking.check_out_time = timezone.now()
        booking.save()
        return Response({"message": "Checked out successfully."})
