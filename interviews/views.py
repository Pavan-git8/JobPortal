
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_POST
from django.db import transaction

from applications.models import Application
from applications.notifications import send_interview_email

from .models import Interview
from .forms import InterviewForm


@login_required
def schedule_interview(request, application_id):
    if request.user.role != "RECRUITER":
        return HttpResponseForbidden(
            "Only recruiters can schedule interviews."
        )

    application = get_object_or_404(
        Application.objects.select_related(
            "job",
            "applicant",
            "job__company",
        ),
        id=application_id,
        job__company__created_by=request.user,
    )

    if application.status not in ("SHORTLISTED", "ACCEPTED"):
        messages.error(
            request,
            "Only shortlisted or accepted candidates can be scheduled for an interview.",
        )
        return redirect(
            "recruiter_application_detail",
            application_id=application.id,
        )

    if request.method == "POST":
        form = InterviewForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                interview = form.save(commit=False)
                interview.application = application
                interview.created_by = request.user
                interview.save()

            send_interview_email(interview, "scheduled")

            messages.success(
                request,
                "Interview scheduled successfully.",
            )

            return redirect(
                "recruiter_application_detail",
                application_id=application.id,
            )

    else:
        form = InterviewForm()

    return render(
        request,
        "interviews/schedule_interview.html",
        {
            "form": form,
            "application": application,
            "page_title": "Schedule Interview",
        },
    )


@login_required
def edit_interview(request, interview_id):
    if request.user.role != "RECRUITER":
        return HttpResponseForbidden(
            "Only recruiters can edit interviews."
        )

    interview = get_object_or_404(
        Interview.objects.select_related(
            "application",
            "application__job",
            "application__job__company",
            "application__applicant",
        ),
        id=interview_id,
        application__job__company__created_by=request.user,
    )

    if interview.status != "SCHEDULED":
        messages.error(
            request,
            "Only scheduled interviews can be edited.",
        )
        return redirect(
            "recruiter_application_detail",
            application_id=interview.application_id,
        )

    if request.method == "POST":
        form = InterviewForm(request.POST, instance=interview)

        if form.is_valid():
            details_changed = form.has_changed()

            with transaction.atomic():
                interview = form.save()

            if details_changed:
                send_interview_email(interview, "updated")

            messages.success(
                request,
                "Interview updated successfully.",
            )

            return redirect(
                "recruiter_application_detail",
                application_id=interview.application_id,
            )

    else:
        form = InterviewForm(instance=interview)

    return render(
        request,
        "interviews/schedule_interview.html",
        {
            "form": form,
            "application": interview.application,
            "page_title": "Edit Interview",
        },
    )


@login_required
@require_POST
def update_interview_status(request, interview_id):
    if request.user.role != "RECRUITER":
        return HttpResponseForbidden(
            "Only recruiters can update interviews."
        )

    interview = get_object_or_404(
        Interview.objects.select_related(
            "application",
            "application__job",
            "application__job__company",
            "application__applicant",
        ),
        id=interview_id,
        application__job__company__created_by=request.user,
    )

    new_status = request.POST.get("status")
    valid_statuses = dict(Interview.STATUS_CHOICES)

    if new_status not in valid_statuses:
        messages.error(request, "Invalid interview status.")

    elif interview.status != "SCHEDULED":
        messages.error(request, "This interview is already closed.")

    elif new_status == "SCHEDULED":
        messages.error(request, "Invalid interview status transition.")

    else:
        with transaction.atomic():
            interview.status = new_status
            interview.save(update_fields=["status", "updated_at"])

        event = (
            "completed"
            if new_status == "COMPLETED"
            else "cancelled"
        )

        send_interview_email(interview, event)

        messages.success(
            request,
            "Interview status updated.",
        )

    return redirect(
        "recruiter_application_detail",
        application_id=interview.application_id,
    )


@login_required
def my_interviews(request):
    if request.user.role != "JOB_SEEKER":
        return HttpResponseForbidden(
            "Only candidates can view this page."
        )

    interviews = (
        Interview.objects.filter(
            application__applicant=request.user,
        )
        .select_related(
            "application",
            "application__job",
            "application__job__company",
        )
        .order_by("scheduled_at")
    )

    return render(
        request,
        "interviews/my_interviews.html",
        {"interviews": interviews},
    )
