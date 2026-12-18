import unittest

from app import app


class PortfolioSmokeTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_homepage_renders(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"SITIJ", response.data)
        self.assertIn(b"Chest X-Ray Classifier", response.data)

    def test_contact_rejects_invalid_email(self):
        response = self.client.post(
            "/contact",
            data={"name": "Sitij", "email": "not-an-email", "message": "Hello"},
        )
        self.assertEqual(response.status_code, 400)

    def test_contact_is_transparent_about_demo_mode(self):
        response = self.client.post(
            "/contact",
            data={"name": "Sitij", "email": "sitij@example.com", "message": "Hello"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"not connected to an email service", response.data)


if __name__ == "__main__":
    unittest.main()
