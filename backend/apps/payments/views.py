from rest_framework import viewsets, permissions
from django.utils import timezone
from .models import Payment
from .serializers import PaymentSerializer, PaymentCreateSerializer


class PaymentViewSet(viewsets.ModelViewSet):
    """ViewSet for payment operations."""
    queryset = Payment.objects.select_related('member__user', 'membership').all()
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['status', 'payment_type', 'payment_method']

    def get_serializer_class(self):
        if self.action == 'create':
            return PaymentCreateSerializer
        return PaymentSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_admin or user.role == 'staff':
            return self.queryset
        if hasattr(user, 'member_profile'):
            return self.queryset.filter(member=user.member_profile)
        return self.queryset.none()

    def perform_create(self, serializer):
        payment = serializer.save(status='completed', paid_at=timezone.now())
