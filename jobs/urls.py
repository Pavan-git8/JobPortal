
from django.urls import path
from . import views

urlpatterns = [
    path("", views.job_list, name="job_list"),
    path("details/<int:job_id>/", views.job_detail, name="job_detail"),

    # Recruiter job management
    path("create/", views.create_job, name="create_job"),
    path("edit/<int:job_id>/", views.edit_job, name="edit_job"),
    path(
        "status/<int:job_id>/<str:new_status>/",
        views.update_job_status,
        name="update_job_status"
    ),
    path("delete/<int:job_id>/", views.delete_job, name="delete_job"),
]
