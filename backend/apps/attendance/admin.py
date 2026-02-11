from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['member', 'check_in', 'check_out', 'duration_minutes']
    list_filter = ['check_in']
    search_fields = ['member__member_id', 'member__user__first_name']
    raw_id_fields = ['member']
