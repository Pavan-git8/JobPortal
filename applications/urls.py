from django.urls import path
from . import views

urlpatterns = [
    path(
        "apply/<int:job_id>/",
        views.apply_job,
        name="apply_job"
    ),

    path(
        "my-applications/",
        views.my_applications,
        name="my_applications"
    ),

    path(
        "recruiter/application/<int:application_id>/",
        views.recruiter_application_detail,
        name="recruiter_application_detail"
    ),
]