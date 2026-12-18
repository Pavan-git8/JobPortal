
from django.contrib import admin
from .models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "company",
        "job_type",
        "experience_level",
        "location",
        "min_salary",
        "max_salary",
        "status",
        "application_deadline",
    )

    list_filter = (
        "status",
        "job_type",
        "experience_level",
        "location",
    )

    search_fields = (
        "title",
        "company__name",
        "required_skills",
        "location",
    )

    ordering = ("-created_at",)

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    list_per_page = 20
