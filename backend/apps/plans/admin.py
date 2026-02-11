from django.contrib import admin
from .models import MembershipPlan, MemberMembership


@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):
    list_display = ['name', 'duration_type', 'price', 'discount_price', 'is_active', 'is_featured']
    list_filter = ['duration_type', 'is_active', 'is_featured']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(MemberMembership)
class MemberMembershipAdmin(admin.ModelAdmin):
    list_display = ['member', 'plan', 'start_date', 'end_date', 'status', 'amount_paid']
    list_filter = ['status', 'plan']
    search_fields = ['member__member_id', 'member__user__first_name']
    raw_id_fields = ['member']
