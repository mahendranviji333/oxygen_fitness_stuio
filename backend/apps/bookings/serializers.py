from rest_framework import serializers
from .models import TimeSlot, Booking


class TimeSlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeSlot
        fields = ['id', 'name', 'start_time', 'end_time', 'max_capacity', 'is_active']


class TimeSlotAvailabilitySerializer(serializers.ModelSerializer):
    available_spots = serializers.SerializerMethodField()

    class Meta:
        model = TimeSlot
        fields = ['id', 'name', 'start_time', 'end_time', 'max_capacity', 'available_spots']

    def get_available_spots(self, obj):
        date = self.context.get('date')
        if date:
            return obj.get_availability(date)
        return obj.max_capacity


class BookingSerializer(serializers.ModelSerializer):
    slot_name = serializers.CharField(source='slot.name', read_only=True)
    slot_time = serializers.SerializerMethodField()
    member_name = serializers.CharField(source='member.user.get_full_name', read_only=True)

    class Meta:
        model = Booking
        fields = [
            'id', 'member', 'slot', 'slot_name', 'slot_time', 'date',
            'status', 'trainer', 'member_name', 'check_in_time',
            'check_out_time', 'notes', 'created_at',
        ]
        read_only_fields = ['id', 'check_in_time', 'check_out_time', 'created_at']

    def get_slot_time(self, obj):
        return f"{obj.slot.start_time.strftime('%H:%M')} - {obj.slot.end_time.strftime('%H:%M')}"


class BookingCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['slot', 'date', 'trainer', 'notes']

    def validate(self, attrs):
        slot = attrs['slot']
        date = attrs['date']

        # Ensure member profile exists
        user = self.context['request'].user
        if not hasattr(user, 'member_profile'):
            from apps.members.models import Member
            Member.objects.create(user=user)

        member = user.member_profile

        # Check availability
        if slot.get_availability(date) <= 0:
            raise serializers.ValidationError("This slot is fully booked for the selected date.")

        # Check if member already booked this slot
        if Booking.objects.filter(
            member=member, slot=slot, date=date,
            status__in=['confirmed', 'checked_in']
        ).exists():
            raise serializers.ValidationError("You already have a booking for this slot.")

        return attrs

    def create(self, validated_data):
        validated_data['member'] = self.context['request'].user.member_profile
        return super().create(validated_data)
