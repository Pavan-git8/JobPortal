
from django.urls import path
from . import views

urlpatterns = [
    path(
        "recruiter/",
        views.recruiter_analytics,
        name="recruiter_analytics"
    ),
]
