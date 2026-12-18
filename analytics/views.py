
import json
from datetime import datetime

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Count, Q
from django.shortcuts import render
from django.utils import timezone

from applications.models import Application
from interviews.models import Interview
from jobs.models import Job


@login_required
def recruiter_analytics(request):

    if getattr(request.user, "role", None) != "RECRUITER":
        raise PermissionDenied("Recruiter access required.")

    # Only include jobs owned by this recruiter.
    recruiter_jobs = Job.objects.filter(
        company__created_by=request.user
    )

    applications = Application.objects.filter(
        job__in=recruiter_jobs
    ).select_related(
        "job", "job__company", "applicant"
    )

    total_applications = applications.count()

    # Application status statistics.
    status_counts = {
        item["status"]: item["total"]
        for item in applications.values("status").annotate(
            total=Count("id")
        )
    }

    pending = status_counts.get("PENDING", 0)
    reviewing = status_counts.get("REVIEWING", 0)
    shortlisted = status_counts.get("SHORTLISTED", 0)
    rejected = status_counts.get("REJECTED", 0)
    accepted = status_counts.get("ACCEPTED", 0)

    # Recruitment conversion rates.
    def percentage(value, total):
        if total == 0:
            return 0
        return round((value / total) * 100, 1)

    shortlist_rate = percentage(shortlisted, total_applications)
    acceptance_rate = percentage(accepted, total_applications)
    rejection_rate = percentage(rejected, total_applications)

    # Job statistics.
    total_jobs = recruiter_jobs.count()
    open_jobs = recruiter_jobs.filter(status="OPEN").count()
    closed_jobs = recruiter_jobs.filter(status="CLOSED").count()
    draft_jobs = recruiter_jobs.filter(status="DRAFT").count()

    # Interview statistics, restricted to this recruiter's applications.
    interviews = Interview.objects.filter(
        application__job__in=recruiter_jobs
    ).select_related(
        "application",
        "application__job",
        "application__applicant"
    )

    total_interviews = interviews.count()
    scheduled_interviews = interviews.filter(status="SCHEDULED").count()
    completed_interviews = interviews.filter(status="COMPLETED").count()
    cancelled_interviews = interviews.filter(status="CANCELLED").count()

    upcoming_interviews = interviews.filter(
        status="SCHEDULED",
        scheduled_at__gte=timezone.now()
    ).order_by("scheduled_at")[:5]

    # Monthly applications for the last six months.
    today = timezone.localdate()
    first_day_this_month = today.replace(day=1)

    month_labels = []
    month_keys = []

    for offset in range(5, -1, -1):
        month_number = first_day_this_month.month - offset
        year = first_day_this_month.year

        while month_number <= 0:
            month_number += 12
            year -= 1

        month_keys.append((year, month_number))
        month_labels.append(
            datetime(year, month_number, 1).strftime("%b %Y")
        )

    monthly_counts = {}

    for applied_at in applications.values_list("applied_at", flat=True):
        if applied_at is None:
            continue

        if timezone.is_aware(applied_at):
            local_date = timezone.localtime(applied_at).date()
        else:
            local_date = applied_at.date()

        key = (local_date.year, local_date.month)
        monthly_counts[key] = monthly_counts.get(key, 0) + 1

    month_values = [
        monthly_counts.get(key, 0)
        for key in month_keys
    ]

    # Top 10 jobs by application count and outcomes.
    job_rows = (
        recruiter_jobs.annotate(
            application_count=Count("applications"),
            shortlisted_count=Count(
                "applications",
                filter=Q(applications__status="SHORTLISTED")
            ),
            accepted_count=Count(
                "applications",
                filter=Q(applications__status="ACCEPTED")
            )
        )
        .order_by("-application_count", "title")[:10]
    )

    job_labels = [job.title for job in job_rows]
    job_values = [job.application_count for job in job_rows]

    # Recent applications.
    recent_applications = applications.order_by("-applied_at")[:10]

    context = {
        "total_applications": total_applications,
        "pending": pending,
        "reviewing": reviewing,
        "shortlisted": shortlisted,
        "rejected": rejected,
        "accepted": accepted,

        "shortlist_rate": shortlist_rate,
        "acceptance_rate": acceptance_rate,
        "rejection_rate": rejection_rate,

        "total_jobs": total_jobs,
        "open_jobs": open_jobs,
        "closed_jobs": closed_jobs,
        "draft_jobs": draft_jobs,

        "total_interviews": total_interviews,
        "scheduled_interviews": scheduled_interviews,
        "completed_interviews": completed_interviews,
        "cancelled_interviews": cancelled_interviews,
        "upcoming_interviews": upcoming_interviews,

        "job_rows": job_rows,
        "recent_applications": recent_applications,

        "status_labels": json.dumps([
            "Pending", "Reviewing", "Shortlisted", "Rejected", "Accepted"
        ]),
        "status_values": json.dumps([
            pending, reviewing, shortlisted, rejected, accepted
        ]),

        "month_labels": json.dumps(month_labels),
        "month_values": json.dumps(month_values),

        "job_labels": json.dumps(job_labels),
        "job_values": json.dumps(job_values),
    }

    return render(
        request,
        "analytics/recruiter_dashboard.html",
        context
    )
