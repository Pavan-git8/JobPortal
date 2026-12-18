from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden

from .models import Company


@login_required
def create_company(request):

    if request.user.role != "RECRUITER":
        return HttpResponseForbidden("Only recruiters can create companies.")

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        industry = request.POST.get("industry", "OTHER")
        description = request.POST.get("description", "").strip()
        website = request.POST.get("website", "").strip()
        location = request.POST.get("location", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()

        if not name:
            messages.error(request, "Company name is required.")
        elif Company.objects.filter(name__iexact=name).exists():
            messages.error(request, "This company already exists.")
        else:
            Company.objects.create(
                name=name,
                industry=industry,
                description=description,
                website=website,
                location=location,
                email=email,
                phone=phone,
                created_by=request.user,
            )

            messages.success(request, "Company created successfully.")
            return redirect("dashboard")

    return render(request, "companies/create_company.html")