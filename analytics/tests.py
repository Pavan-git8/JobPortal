
from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from companies.models import Company
from jobs.models import Job
from applications.models import Application


class RecruiterAnalyticsTests(TestCase):

    def setUp(self):
        self.recruiter = User.objects.create_user(
            email="recruiter@test.com",
            password="TestPass123",
            role="RECRUITER"
        )

        self.candidate = User.objects.create_user(
            email="candidate@test.com",
            password="TestPass123",
            role="JOB_SEEKER"
        )

        self.company = Company.objects.create(
            name="Test Company",
            created_by=self.recruiter
        )

        self.job = Job.objects.create(
            title="Python Developer",
            description="Python and Django developer",
            company=self.company,
            status="OPEN"
        )

    def test_recruiter_can_access_analytics(self):
        self.client.force_login(self.recruiter)

        response = self.client.get(
            reverse("recruiter_analytics")
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "analytics/recruiter_dashboard.html"
        )

    def test_candidate_cannot_access_analytics(self):
        self.client.force_login(self.candidate)

        response = self.client.get(
            reverse("recruiter_analytics")
        )

        self.assertEqual(response.status_code, 403)

    def test_anonymous_user_is_redirected(self):
        response = self.client.get(
            reverse("recruiter_analytics")
        )

        self.assertEqual(response.status_code, 302)

    def test_analytics_shows_recruiter_job_count(self):
        Application.objects.create(
            applicant=self.candidate,
            job=self.job,
            resume="application_resumes/test.pdf",
            status="ACCEPTED"
        )

        self.client.force_login(self.recruiter)

        response = self.client.get(
            reverse("recruiter_analytics")
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["total_jobs"], 1)
        self.assertEqual(response.context["total_applications"], 1)
        self.assertEqual(response.context["accepted"], 1)
