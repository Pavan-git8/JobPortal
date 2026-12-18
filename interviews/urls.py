from django.urls import path
from . import views

urlpatterns = [
    path(
        "schedule/<int:application_id>/",
        views.schedule_interview,
        name="schedule_interview",
    ),
    path(
        "edit/<int:interview_id>/",
        views.edit_interview,
        name="edit_interview",
    ),
    path(
        "status/<int:interview_id>/",
        views.update_interview_status,
        name="update_interview_status",
    ),
    path(
        "my-interviews/",
        views.my_interviews,
        name="my_interviews",
    ),
]