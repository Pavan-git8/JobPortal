
from django.db import models
from django.conf import settings


class Company(models.Model):
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="companies"
)

    INDUSTRY_CHOICES = [
        ("IT", "Information Technology"),
        ("FINANCE", "Finance"),
        ("HEALTHCARE", "Healthcare"),
        ("EDUCATION", "Education"),
        ("MANUFACTURING", "Manufacturing"),
        ("OTHER", "Other"),
    ]

    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    industry = models.CharField(
        max_length=50,
        choices=INDUSTRY_CHOICES,
        default="OTHER"
    )
    website = models.URLField(blank=True)
    location = models.CharField(max_length=200, blank=True)
    logo = models.URLField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
