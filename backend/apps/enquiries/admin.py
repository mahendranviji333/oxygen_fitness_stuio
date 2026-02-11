from django.contrib import admin
from .models import Enquiry, EnquiryFollowUp


class EnquiryFollowUpInline(admin.TabularInline):
    model = EnquiryFollowUp
    extra = 0


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email', 'source', 'status', 'assigned_to', 'created_at']
    list_filter = ['status', 'source', 'created_at']
    search_fields = ['name', 'email', 'phone']
    raw_id_fields = ['assigned_to', 'converted_member', 'interested_plan']
    inlines = [EnquiryFollowUpInline]
