from django.test import TestCase
from django.urls import reverse


class DashboardAuthTests(TestCase):
    def test_home_requires_login(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(
            response,
            "/accounts/login/?next=/",
            fetch_redirect_response=False,
        )
