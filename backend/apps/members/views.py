from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import Member
from .serializers import MemberSerializer, MemberCreateSerializer, MemberListSerializer


class IsAdminOrSelf(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user.is_admin or obj.user == request.user


class MemberViewSet(viewsets.ModelViewSet):
    """ViewSet for member operations."""
    queryset = Member.objects.select_related('user', 'assigned_trainer').all()
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'gender', 'assigned_trainer']
    search_fields = ['user__first_name', 'user__last_name', 'member_id', 'user__email']

    def get_serializer_class(self):
        if self.action == 'create':
            return MemberCreateSerializer
        if self.action == 'list':
            return MemberListSerializer
        return MemberSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_admin or user.role == 'staff':
            return self.queryset
        return self.queryset.filter(user=user)

    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current member's profile."""
        try:
            member = Member.objects.get(user=request.user)
            serializer = MemberSerializer(member)
            return Response(serializer.data)
        except Member.DoesNotExist:
            return Response(
                {"detail": "Member profile not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
