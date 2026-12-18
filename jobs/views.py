
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Job
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect
from .forms import JobForm
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_POST


def job_list(request):

    jobs = Job.objects.filter(status="OPEN").select_related("company")

    # Get search and filter values
    search = request.GET.get("search", "").strip()
    location = request.GET.get("location", "").strip()
    company = request.GET.get("company", "").strip()
    experience = request.GET.get("experience", "").strip()
    job_type = request.GET.get("job_type", "").strip()

    # Search by title, company or description
    if search:
        jobs = jobs.filter(
            Q(title__icontains=search) |
            Q(company__name__icontains=search) |
            Q(description__icontains=search)
        )

    # Filter by location
    if location:
        jobs = jobs.filter(location__icontains=location)

    # Filter by company
    if company:
        jobs = jobs.filter(company__name__icontains=company)

    # Filter by experience
    if experience:
        jobs = jobs.filter(experience_level__icontains=experience)

    # Filter by job type
    if job_type:
        jobs = jobs.filter(job_type__icontains=job_type)

    context = {
        "jobs": jobs,
        "search": search,
        "location": location,
        "company": company,
        "experience": experience,
        "job_type": job_type,
    }

    return render(request, "jobs/job_list.html", context)

def job_detail(request, job_id):

    job = get_object_or_404(
    Job.objects.select_related("company"),
    id=job_id,
    status="OPEN"
    )

    return render(
        request,
        "jobs/job_detail.html",
        {"job": job}
    )

@login_required
def create_job(request):

    if request.user.role != "RECRUITER":
        return redirect("job_list")

    if request.method == "POST":
        form = JobForm(request.POST, user=request.user)

        if form.is_valid():
            job = form.save(commit=False)
            job.status = "DRAFT"
            job.save()

            messages.success(
                request,
                "Job created successfully as a draft."
            )

            return redirect("recruiter_dashboard")

    else:
        form = JobForm(user=request.user)

    return render(
        request,
        "jobs/create_job.html",
        {"form": form}
    )


@login_required
def edit_job(request, job_id):
    if request.user.role != "RECRUITER":
        return HttpResponseForbidden("Recruiter access required.")

    job = get_object_or_404(
        Job.objects.filter(company__created_by=request.user),
        pk=job_id
    )

    if request.method == "POST":
        form = JobForm(request.POST, instance=job, user=request.user)

        if form.is_valid():
            form.save()
            messages.success(request, "Job updated successfully.")
            return redirect("recruiter_dashboard")
    else:
        form = JobForm(instance=job, user=request.user)

    return render(request, "jobs/edit_job.html", {
        "form": form,
        "job": job
    })


@login_required
@require_POST
def update_job_status(request, job_id, new_status):
    if request.user.role != "RECRUITER":
        return HttpResponseForbidden("Recruiter access required.")

    if new_status not in ["OPEN", "CLOSED"]:
        return HttpResponseForbidden("Invalid job status.")

    job = get_object_or_404(
        Job.objects.filter(company__created_by=request.user),
        pk=job_id
    )

    job.status = new_status
    job.save(update_fields=["status", "updated_at"])

    messages.success(
        request,
        f"Job status changed to {job.get_status_display()}."
    )
    return redirect("recruiter_dashboard")


@login_required
@require_POST
def delete_job(request, job_id):
    if request.user.role != "RECRUITER":
        return HttpResponseForbidden("Recruiter access required.")

    job = get_object_or_404(
        Job.objects.filter(company__created_by=request.user),
        pk=job_id
    )

    if job.applications.exists():
        messages.error(
            request,
            "This job has applications and cannot be deleted. Close the job instead."
        )
        return redirect("recruiter_dashboard")

    job.delete()
    messages.success(request, "Job deleted successfully.")
    return redirect("recruiter_dashboard")

