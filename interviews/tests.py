
from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from accounts.models import User
from companies.models import Company
from jobs.models import Job
from applications.models import Application
from interviews.models import Interview


class InterviewModelTests(TestCase):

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

        self.application = Application.objects.create(
            applicant=self.candidate,
            job=self.job,
            resume="application_resumes/test.pdf",
            status="SHORTLISTED"
        )

    def test_interview_creation(self):
        interview = Interview.objects.create(
            application=self.application,
            scheduled_at=timezone.now() + timedelta(days=2),
            created_by=self.recruiter
        )

        self.assertEqual(interview.status, "SCHEDULED")
        self.assertEqual(interview.duration_minutes, 30)
        self.assertEqual(interview.application, self.application)

    def test_interview_status_update(self):
        interview = Interview.objects.create(
            application=self.application,
            scheduled_at=timezone.now() + timedelta(days=2),
            created_by=self.recruiter
        )

        interview.status = "COMPLETED"
        interview.save()

        interview.refresh_from_db()
        self.assertEqual(interview.status, "COMPLETED")

    def test_interview_string_representation(self):
        interview = Interview.objects.create(
            application=self.application,
            scheduled_at=timezone.now() + timedelta(days=2),
            created_by=self.recruiter
        )

        self.assertIn("candidate@test.com", str(interview))
        self.assertIn("Python Developer", str(interview))
