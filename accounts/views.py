
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from interviews.models import Interview
from django.contrib.auth import (
    authenticate,
    login,
    logout,
)
from django.contrib.auth.decorators import login_required
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db.models import Q
from django.views.decorators.http import require_POST
from django.utils.http import url_has_allowed_host_and_scheme
from django.http import HttpResponseForbidden

from applications.models import Application
from companies.models import Company
from jobs.models import Job

from .forms import RegistrationForm, ProfileUpdateForm


def register_candidate(request):
    return register_user(request, role="JOB_SEEKER")


def register_recruiter(request):
    return register_user(request, role="RECRUITER")


def register_user(request, role):
    if request.user.is_authenticated:
        return redirect_user_by_role(request.user)

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.role = role
            user.save()

            login(
                request,
                user,
                backend="django.contrib.auth.backends.ModelBackend"
            )

            messages.success(
                request,
                "Your account has been created successfully."
            )

            return redirect_user_by_role(user)

    else:
        form = RegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {
            "form": form,
            "role": role,
        }
    )


def user_login(request):
    if request.user.is_authenticated:
        return redirect_user_by_role(request.user)

    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        next_url = request.POST.get("next", "")

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            if not user.is_active:
                messages.error(
                    request,
                    "Your account is inactive. Contact support."
                )
                return render(request, "accounts/login.html")

            login(request, user)

            messages.success(
                request,
                "Welcome back!"
            )

            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure()
            ):
                return redirect(next_url)

            return redirect_user_by_role(user)

        messages.error(
            request,
            "Invalid email or password."
        )

    return render(request, "accounts/login.html")


@require_POST
@login_required
def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("login")


def redirect_user_by_role(user):
    if user.role == "RECRUITER":
        return redirect("recruiter_dashboard")

    return redirect("dashboard")

@login_required
def dashboard(request):
    if request.user.role == "RECRUITER":
        return redirect("recruiter_dashboard")

    applications = Application.objects.filter(
        applicant=request.user
    ).select_related(
        "job",
        "job__company"
    )

    now = timezone.now()

    upcoming_interviews = Interview.objects.filter(
        application__applicant=request.user,
        status="SCHEDULED",
        scheduled_at__gte=now
    ).select_related(
        "application",
        "application__job",
        "application__job__company"
    ).order_by("scheduled_at")

    context = {
        "applications": applications.order_by("-applied_at")[:5],
        "total_applications": applications.count(),
        "pending": applications.filter(status="PENDING").count(),
        "reviewing": applications.filter(status="REVIEWING").count(),
        "shortlisted": applications.filter(status="SHORTLISTED").count(),
        "rejected": applications.filter(status="REJECTED").count(),
        "accepted": applications.filter(status="ACCEPTED").count(),

        # Interview information
        "upcoming_interviews": upcoming_interviews[:3],
        "upcoming_interview_count": upcoming_interviews.count(),
    }

    return render(
        request,
        "accounts/dashboard.html",
        context
    )

@login_required
def recruiter_dashboard(request):
    if request.user.role != "RECRUITER":
        return HttpResponseForbidden(
            "Only recruiters can access this page."
        )

    companies = Company.objects.filter(
        created_by=request.user
    )

    jobs = Job.objects.filter(
        company__created_by=request.user
    ).select_related(
        "company"
    ).order_by("-created_at")

    all_applications = Application.objects.filter(
        job__company__created_by=request.user
    ).select_related(
        "applicant",
        "job",
        "job__company"
    ).order_by("-applied_at")

    total_applications = all_applications.count()

    status_counts = {
        "pending": all_applications.filter(status="PENDING").count(),
        "reviewing": all_applications.filter(status="REVIEWING").count(),
        "shortlisted": all_applications.filter(status="SHORTLISTED").count(),
        "rejected": all_applications.filter(status="REJECTED").count(),
        "accepted": all_applications.filter(status="ACCEPTED").count(),
    }

    applications = all_applications

    search = request.GET.get("search", "").strip()
    selected_status = request.GET.get("status", "").strip()
    selected_job = request.GET.get("job", "").strip()

    if search:
        applications = applications.filter(
            Q(applicant__email__icontains=search)
            | Q(applicant__first_name__icontains=search)
            | Q(applicant__last_name__icontains=search)
            | Q(job__title__icontains=search)
            | Q(job__company__name__icontains=search)
        )

    valid_statuses = dict(Application.STATUS_CHOICES)

    if selected_status in valid_statuses:
        applications = applications.filter(
            status=selected_status
        )
    else:
        selected_status = ""

    if selected_job.isdigit():
        applications = applications.filter(
            job_id=int(selected_job)
        )
    else:
        selected_job = ""

    context = {
        "companies": companies,
        "jobs": jobs,
        "total_companies": companies.count(),
        "total_jobs": jobs.count(),
        "open_jobs": jobs.filter(status="OPEN").count(),
        "total_applications": total_applications,
        **status_counts,
        "applications": applications,
        "search": search,
        "selected_status": selected_status,
        "selected_job": selected_job,
        "status_choices": Application.STATUS_CHOICES,
    }

    return render(
        request,
        "accounts/recruiter_dashboard.html",
        context
    )


@login_required
def edit_profile(request):
    if request.method == "POST":
        form = ProfileUpdateForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your profile has been updated."
            )
            return redirect("edit_profile")

    else:
        form = ProfileUpdateForm(instance=request.user)

    return render(
        request,
        "accounts/profile.html",
        {"form": form}
    )


@login_required
def change_password(request):
    if request.method == "POST":
        current_password = request.POST.get("current_password", "")
        new_password = request.POST.get("new_password", "")
        confirm_password = request.POST.get("confirm_password", "")

        if not request.user.check_password(current_password):
            messages.error(
                request,
                "Your current password is incorrect."
            )

        elif new_password != confirm_password:
            messages.error(
                request,
                "The new passwords do not match."
            )

        else:
            try:
                validate_password(new_password, user=request.user)
            except ValidationError as error:
                for message in error.messages:
                    messages.error(request, message)
            else:
                request.user.set_password(new_password)
                request.user.save(update_fields=["password"])

                # Keep the user logged in after password change.
                from django.contrib.auth import update_session_auth_hash
                update_session_auth_hash(request, request.user)

                messages.success(
                    request,
                    "Your password has been changed successfully."
                )
                return redirect("change_password")

    return render(
        request,
        "accounts/change_password.html"
    )
