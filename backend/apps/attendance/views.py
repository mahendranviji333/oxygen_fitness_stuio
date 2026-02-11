from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from django.conf import settings

from .models import Attendance
from .serializers import AttendanceSerializer, CheckInSerializer, OccupancySerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    """ViewSet for attendance tracking."""
    queryset = Attendance.objects.select_related('member__user').all()
    serializer_class = AttendanceSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['member', 'check_in']

    def get_queryset(self):
        user = self.request.user
        if user.is_admin or user.role == 'staff':
            return self.queryset
        if hasattr(user, 'member_profile'):
            return self.queryset.filter(member=user.member_profile)
        return self.queryset.none()

    @action(detail=False, methods=['post'])
    def check_in(self, request):
        """Check in a member to the gym."""
        serializer = CheckInSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)

        attendance = Attendance.objects.create(
            member=serializer.validated_data['member'],
            check_in=timezone.now(),
        )
        return Response(
            AttendanceSerializer(attendance).data,
            status=status.HTTP_201_CREATED,
        )

    @action(detail=False, methods=['post'])
    def check_out(self, request):
        """Check out a member from the gym."""
        from apps.members.models import Member

        user = request.user
        member_id = request.data.get('member_id')

        if user.is_admin and member_id:
            attendance = Attendance.objects.filter(
                member_id=member_id, check_out__isnull=True
            ).first()
        else:
            try:
                member = Member.objects.get(user=user)
            except Member.DoesNotExist:
                return Response(
                    {"error": "Member profile not found."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            attendance = Attendance.objects.filter(
                member=member, check_out__isnull=True
            ).first()

        if not attendance:
            return Response(
                {"error": "No active check-in found."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        attendance.check_out = timezone.now()
        attendance.save()
        return Response(AttendanceSerializer(attendance).data)

    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def occupancy(self, request):
        """Get current gym occupancy (public endpoint)."""
        current = Attendance.get_current_occupancy()
        max_cap = getattr(settings, 'GYM_MAX_CAPACITY', 100)
        data = {
            'current_occupancy': current,
            'max_capacity': max_cap,
            'occupancy_percent': round((current / max_cap) * 100, 1) if max_cap > 0 else 0,
        }
        return Response(data)
