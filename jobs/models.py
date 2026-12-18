
from django.db import models
from django.utils import timezone
from companies.models import Company


class Job(models.Model):

    JOB_TYPE_CHOICES = [
        ("FULL_TIME", "Full Time"),
        ("PART_TIME", "Part Time"),
        ("INTERNSHIP", "Internship"),
        ("CONTRACT", "Contract"),
    ]

    EXPERIENCE_CHOICES = [
        ("FRESHER", "Fresher"),
        ("0-2", "0-2 Years"),
        ("2-5", "2-5 Years"),
        ("5+", "5+ Years"),
    ]

    STATUS_CHOICES = [
        ("DRAFT", "Draft"),
        ("OPEN", "Open"),
        ("CLOSED", "Closed"),
    ]

    title = models.CharField(max_length=200)

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="jobs"
    )

    description = models.TextField()

    required_skills = models.TextField(
        help_text="Enter required skills separated by commas"
    )

    job_type = models.CharField(
        max_length=20,
        choices=JOB_TYPE_CHOICES,
        default="FULL_TIME"
    )

    experience_level = models.CharField(
        max_length=20,
        choices=EXPERIENCE_CHOICES,
        default="FRESHER"
    )

    min_salary = models.PositiveIntegerField(null=True, blank=True)
    max_salary = models.PositiveIntegerField(null=True, blank=True)

    location = models.CharField(max_length=150)

    application_deadline = models.DateField(null=True, blank=True)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="DRAFT"
    )

    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.company.name}"

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["status", "job_type"]),
            models.Index(fields=["location"]),
        ]
