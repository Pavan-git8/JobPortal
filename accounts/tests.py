
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()


class UserModelTests(TestCase):

    def test_create_candidate_user(self):
        user = User.objects.create_user(
            email="candidate@test.com",
            password="TestPass123!",
            role="JOB_SEEKER",
        )

        self.assertEqual(user.email, "candidate@test.com")
        self.assertEqual(user.role, "JOB_SEEKER")
        self.assertTrue(user.check_password("TestPass123!"))

    def test_create_recruiter_user(self):
        user = User.objects.create_user(
            email="recruiter@test.com",
            password="TestPass123!",
            role="RECRUITER",
        )

        self.assertEqual(user.role, "RECRUITER")

    def test_email_is_unique(self):
        User.objects.create_user(
            email="duplicate@test.com",
            password="TestPass123!",
            role="JOB_SEEKER",
        )

        with self.assertRaises(Exception):
            User.objects.create_user(
                email="duplicate@test.com",
                password="TestPass123!",
                role="JOB_SEEKER",
            )


class AuthenticationTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email="candidate@test.com",
            password="TestPass123!",
            role="JOB_SEEKER",
        )

    def test_login_with_valid_credentials(self):
        response = self.client.post(
            reverse("login"),
            {
                "email": "candidate@test.com",
                "password": "TestPass123!",
            },
        )

        self.assertIn(response.status_code, [200, 302])

def test_invalid_password_does_not_authenticate(self):
    user = User.objects.create_user(
        email="candidate@test.com",
        password="CorrectPassword123"
    )

    login_successful = self.client.login(
        email="candidate@test.com",
        password="WrongPassword123"
    )

    self.assertFalse(login_successful)
