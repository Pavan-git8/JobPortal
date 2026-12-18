from django.test import TestCase
from accounts.models import User
from companies.models import Company
from jobs.models import Job
from applications.models import Application


class ApplicationModelTests(TestCase):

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
            description="Python developer required",
            company=self.company,
            status="OPEN"
        )

    def test_application_creation(self):
        application = Application.objects.create(
            applicant=self.candidate,
            job=self.job,
            resume="application_resumes/test.pdf"
        )

        self.assertEqual(application.status, "PENDING")
        self.assertEqual(application.applicant, self.candidate)

    def test_duplicate_application_constraint(self):
        Application.objects.create(
            applicant=self.candidate,
            job=self.job,
            resume="application_resumes/test.pdf"
        )

        from django.db import IntegrityError, transaction

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Application.objects.create(
                    applicant=self.candidate,
                    job=self.job,
                    resume="application_resumes/test2.pdf"
                )