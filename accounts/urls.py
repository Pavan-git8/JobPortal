
from django.urls import path
from . import views

urlpatterns = [
    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),
    path(
        "login/",
        views.user_login,
        name="login"
    ),
    path(
        "logout/",
        views.user_logout,
        name="logout"
    ),
    path(
        "recruiter/dashboard/",
        views.recruiter_dashboard,
        name="recruiter_dashboard"
    ),
    path(
        "register/candidate/",
        views.register_candidate,
        name="register_candidate"
    ),
    path(
        "register/recruiter/",
        views.register_recruiter,
        name="register_recruiter"
    ),
    path(
        "profile/",
        views.edit_profile,
        name="edit_profile"
    ),
    path(
        "change-password/",
        views.change_password,
        name="change_password"
    ),
]

