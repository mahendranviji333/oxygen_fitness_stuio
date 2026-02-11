from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Enquiry, EnquiryFollowUp
from .serializers import EnquirySerializer, EnquiryCreateSerializer, EnquiryFollowUpSerializer


class EnquiryViewSet(viewsets.ModelViewSet):
    """ViewSet for enquiry management."""
    queryset = Enquiry.objects.select_related('interested_plan', 'assigned_to').all()
    filterset_fields = ['status', 'source', 'assigned_to']
    search_fields = ['name', 'email', 'phone']

    def get_permissions(self):
        if self.action == 'create':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_serializer_class(self):
        if self.action == 'create':
            return EnquiryCreateSerializer
        return EnquirySerializer

    @action(detail=True, methods=['post'])
    def add_follow_up(self, request, pk=None):
        """Add a follow-up note to an enquiry."""
        enquiry = self.get_object()
        serializer = EnquiryFollowUpSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(enquiry=enquiry, created_by=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def convert(self, request, pk=None):
        """Mark enquiry as converted."""
        enquiry = self.get_object()
        enquiry.status = 'converted'
        enquiry.save()
        return Response({"message": "Enquiry marked as converted."})
