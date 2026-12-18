
from django.contrib import admin
from .models import Interview


@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "application",
        "scheduled_at",
        "duration_minutes",
        "status",
        "created_by",
    )
    list_filter = ("status", "scheduled_at")
    search_fields = (
        "application__applicant__email",
        "application__job__title",
    )
    readonly_fields = ("created_at", "updated_at")
