from rest_framework import viewsets, permissions
from .models import MembershipPlan, MemberMembership
from .serializers import (
    MembershipPlanSerializer,
    MemberMembershipSerializer,
    MemberMembershipCreateSerializer,
)


class MembershipPlanViewSet(viewsets.ModelViewSet):
    """ViewSet for membership plans."""
    queryset = MembershipPlan.objects.filter(is_active=True)
    serializer_class = MembershipPlanSerializer
    lookup_field = 'slug'

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]


class MemberMembershipViewSet(viewsets.ModelViewSet):
    """ViewSet for member membership subscriptions."""
    queryset = MemberMembership.objects.select_related('plan', 'member').all()
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'create':
            return MemberMembershipCreateSerializer
        return MemberMembershipSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_admin or user.role == 'staff':
            return self.queryset
        if hasattr(user, 'member_profile'):
            return self.queryset.filter(member=user.member_profile)
        return self.queryset.none()
