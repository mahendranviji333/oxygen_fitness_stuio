from django.contrib import admin
from .models import TimeSlot, Booking


@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ['name', 'start_time', 'end_time', 'max_capacity', 'is_active']
    list_filter = ['is_active']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['member', 'slot', 'date', 'status', 'check_in_time', 'check_out_time']
    list_filter = ['status', 'date', 'slot']
    search_fields = ['member__member_id', 'member__user__first_name']
    raw_id_fields = ['member', 'trainer']
