from rest_framework import serializers
from .models import Trainer, TrainerSchedule
from apps.accounts.serializers import UserProfileSerializer


class TrainerScheduleSerializer(serializers.ModelSerializer):
    day_name = serializers.CharField(source='get_day_of_week_display', read_only=True)

    class Meta:
        model = TrainerSchedule
        fields = ['id', 'day_of_week', 'day_name', 'start_time', 'end_time', 'is_available']


class TrainerSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer(read_only=True)
    schedules = TrainerScheduleSerializer(many=True, read_only=True)
    total_members = serializers.IntegerField(read_only=True)

    class Meta:
        model = Trainer
        fields = [
            'id', 'user', 'specialization', 'experience_years',
            'certification', 'bio', 'photo', 'is_available',
            'hourly_rate', 'rating', 'total_members', 'schedules',
            'created_at', 'updated_at',
        ]


class TrainerListSerializer(serializers.ModelSerializer):
    """Simplified trainer serializer for public listing."""
    name = serializers.CharField(source='user.get_full_name', read_only=True)

    class Meta:
        model = Trainer
        fields = [
            'id', 'name', 'specialization', 'experience_years',
            'bio', 'photo', 'is_available', 'rating',
        ]
