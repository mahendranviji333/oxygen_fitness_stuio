from django.contrib import admin
from .models import Trainer, TrainerSchedule


class TrainerScheduleInline(admin.TabularInline):
    model = TrainerSchedule
    extra = 1


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ['user', 'specialization', 'experience_years', 'is_available', 'rating']
    list_filter = ['is_available', 'specialization']
    search_fields = ['user__first_name', 'user__last_name']
    inlines = [TrainerScheduleInline]
