from django.contrib import admin
from .models import Member


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ['member_id', 'user', 'status', 'joined_date', 'membership_expiry']
    list_filter = ['status', 'gender', 'joined_date']
    search_fields = ['member_id', 'user__first_name', 'user__last_name', 'user__email']
    raw_id_fields = ['user', 'assigned_trainer']
