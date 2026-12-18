from django.test import TestCase
from accounts.models import User
from companies.models import Company
from jobs.models import Job


class JobModelTests(TestCase):

    def setUp(self):
        self.recruiter = User.objects.create_user(
            email="recruiter@test.com",
            password="TestPass123",
            role="RECRUITER"
        )

        self.company = Company.objects.create(
            name="Test Company",
            created_by=self.recruiter
        )

    def test_job_creation(self):
        job = Job.objects.create(
            title="Python Developer",
            description="Python and Django developer",
            company=self.company,
            status="OPEN"
        )

        self.assertEqual(job.title, "Python Developer")
        self.assertEqual(job.status, "OPEN")

    def test_job_belongs_to_recruiter_company(self):
        job = Job.objects.create(
            title="Data Analyst",
            description="SQL and Power BI",
            company=self.company,
            status="OPEN"
        )

        self.assertEqual(job.company.created_by, self.recruiter)