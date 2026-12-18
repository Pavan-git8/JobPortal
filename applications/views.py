
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.db import transaction

from jobs.models import Job
from .models import Application, ApplicationStatusHistory
from .notifications import send_application_status_email


@login_required
def apply_job(request, job_id):
    if request.user.role != "JOB_SEEKER":
        return HttpResponseForbidden(
            "Only candidates can apply for jobs."
        )

    job = get_object_or_404(Job, id=job_id, status="OPEN")

    if request.method == "POST":
        resume = request.FILES.get("resume")
        cover_letter = request.POST.get("cover_letter", "").strip()

        if not resume:
            messages.error(request, "Please upload your resume.")
            return redirect("job_detail", job_id=job.id)

        allowed_extensions = (".pdf", ".doc", ".docx")

        if not resume.name.lower().endswith(allowed_extensions):
            messages.error(
                request,
                "Resume must be a PDF, DOC or DOCX file.",
            )
            return redirect("job_detail", job_id=job.id)

        if resume.size > 5 * 1024 * 1024:
            messages.error(
                request,
                "Resume must be 5 MB or smaller.",
            )
            return redirect("job_detail", job_id=job.id)

        with transaction.atomic():
            application, created = Application.objects.get_or_create(
                applicant=request.user,
                job=job,
                defaults={
                    "resume": resume,
                    "cover_letter": cover_letter,
                },
            )

            if not created:
                messages.warning(
                    request,
                    "You have already applied for this job.",
                )
                return redirect("job_detail", job_id=job.id)

            ApplicationStatusHistory.objects.create(
                application=application,
                from_status="",
                to_status="PENDING",
                changed_by=request.user,
                note="Application submitted.",
            )

        messages.success(
            request,
            "Your application was submitted successfully!",
        )
        return redirect("my_applications")

    return render(
        request,
        "applications/apply_job.html",
        {"job": job},
    )


@login_required
def my_applications(request):
    if request.user.role != "JOB_SEEKER":
        return HttpResponseForbidden(
            "Only candidates can access this page."
        )

    applications = (
        Application.objects.filter(applicant=request.user)
        .select_related("job", "job__company")
        .prefetch_related("status_history", "interviews")
    )

    return render(
        request,
        "applications/my_applications.html",
        {"applications": applications},
    )


@login_required
def recruiter_application_detail(request, application_id):
    if request.user.role != "RECRUITER":
        return HttpResponseForbidden(
            "Only recruiters can access this page."
        )

    application = get_object_or_404(
        Application.objects.select_related(
            "applicant",
            "job",
            "job__company",
        ).prefetch_related(
            "status_history",
            "interviews",
        ),
        id=application_id,
        job__company__created_by=request.user,
    )

    if request.method == "POST":
        action = request.POST.get("action")

        if action != "update_application":
            messages.error(request, "Invalid request.")
            return redirect(
                "recruiter_application_detail",
                application_id=application.id,
            )

        new_status = request.POST.get("status")
        valid_statuses = dict(Application.STATUS_CHOICES)

        if new_status not in valid_statuses:
            messages.error(request, "Invalid application status.")
            return redirect(
                "recruiter_application_detail",
                application_id=application.id,
            )

        old_status = application.status
        new_notes = request.POST.get(
            "recruiter_notes", ""
        ).strip()
        status_note = request.POST.get(
            "status_note", ""
        ).strip()

        status_changed = old_status != new_status

        with transaction.atomic():
            application.recruiter_notes = new_notes

            if status_changed:
                application.status = new_status

                ApplicationStatusHistory.objects.create(
                    application=application,
                    from_status=old_status,
                    to_status=new_status,
                    changed_by=request.user,
                    note=status_note,
                )

            application.save(
                update_fields=[
                    "status",
                    "recruiter_notes",
                    "updated_at",
                ]
            )

        # Send email only when the application status changes.
        if status_changed:
            result = send_application_status_email(
                application,
                old_status,
                new_status,
                status_note,
            )

            print("EMAIL RESULT:", result)
        else:
            print("Status unchanged. No email sent.")

        messages.success(
            request,
            "Application details updated successfully.",
        )

        return redirect(
            "recruiter_application_detail",
            application_id=application.id,
        )

    return render(
        request,
        "applications/recruiter_application_detail.html",
        {
            "application": application,
            "status_choices": Application.STATUS_CHOICES,
        },
    )
