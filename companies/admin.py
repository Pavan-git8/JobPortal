
from django.contrib import admin
from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):

    list_display = (
    "name",
    "industry",
    "location",
    "email",
    "created_by",
    "is_active",
    "created_at",
)

    list_filter = (
        "industry",
        "is_active",
        "created_at",
        "created_by",
    )

    search_fields = (
        "name",
        "industry",
        "location",
        "email",
        "created_by__email",
    )

    ordering = ("-created_at",)

    readonly_fields = (
        "created_at",
        "updated_at",
    )
