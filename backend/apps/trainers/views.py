from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Trainer, TrainerSchedule
from .serializers import TrainerSerializer, TrainerListSerializer, TrainerScheduleSerializer


class TrainerViewSet(viewsets.ModelViewSet):
    """ViewSet for trainer operations."""
    queryset = Trainer.objects.select_related('user').prefetch_related('schedules').all()
    search_fields = ['user__first_name', 'user__last_name', 'specialization']

    def get_permissions(self):
        if self.action in ['list', 'retrieve', 'public']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_serializer_class(self):
        if self.action in ['list', 'public']:
            return TrainerListSerializer
        return TrainerSerializer

    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def public(self, request):
        """Public listing of available trainers."""
        trainers = self.queryset.filter(is_available=True)
        serializer = TrainerListSerializer(trainers, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def schedule(self, request, pk=None):
        """Get trainer's schedule."""
        trainer = self.get_object()
        schedules = trainer.schedules.filter(is_available=True)
        serializer = TrainerScheduleSerializer(schedules, many=True)
        return Response(serializer.data)


class TrainerScheduleViewSet(viewsets.ModelViewSet):
    """ViewSet for trainer schedule management."""
    queryset = TrainerSchedule.objects.all()
    serializer_class = TrainerScheduleSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        trainer_id = self.kwargs.get('trainer_pk')
        if trainer_id:
            return self.queryset.filter(trainer_id=trainer_id)
        return self.queryset
