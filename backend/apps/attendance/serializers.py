from rest_framework import serializers
from .models import Attendance


class AttendanceSerializer(serializers.ModelSerializer):
    member_name = serializers.CharField(source='member.user.get_full_name', read_only=True)
    member_id = serializers.CharField(source='member.member_id', read_only=True)

    class Meta:
        model = Attendance
        fields = [
            'id', 'member', 'member_name', 'member_id',
            'check_in', 'check_out', 'duration_minutes', 'created_at',
        ]
        read_only_fields = ['id', 'duration_minutes', 'created_at']


class CheckInSerializer(serializers.Serializer):
    member_id = serializers.IntegerField(required=False)

    def validate(self, attrs):
        from apps.members.models import Member
        user = self.context['request'].user

        if user.is_admin and 'member_id' in attrs:
            try:
                attrs['member'] = Member.objects.get(id=attrs['member_id'])
            except Member.DoesNotExist:
                raise serializers.ValidationError("Member not found.")
        else:
            # Try to get or auto-create member profile
            try:
                attrs['member'] = Member.objects.get(user=user)
            except Member.DoesNotExist:
                if user.role == 'member':
                    attrs['member'] = Member.objects.create(user=user)
                else:
                    raise serializers.ValidationError(
                        "No member profile found. Please contact the front desk."
                    )

        # Check if already checked in
        if Attendance.objects.filter(member=attrs['member'], check_out__isnull=True).exists():
            raise serializers.ValidationError("Member is already checked in.")

        return attrs


class OccupancySerializer(serializers.Serializer):
    current_occupancy = serializers.IntegerField()
    max_capacity = serializers.IntegerField()
    occupancy_percent = serializers.FloatField()
