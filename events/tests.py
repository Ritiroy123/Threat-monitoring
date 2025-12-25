from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from users.models import User
from events.models import Event
from alerts.models import Alert


class BaseAPITestCase(APITestCase):

    def create_user(self, username, password, role):
        return User.objects.create_user(
            username=username,
            password=password,
            role=role
        )

    def get_token(self, username, password):
        url = "/api/auth/login/"
        response = self.client.post(
            url,
            {"username": username, "password": password},
            format="json"
        )
        return response.data["access"]

class EventAPITests(BaseAPITestCase):

    def test_admin_can_create_event(self):
        admin = self.create_user("admin1", "pass123", User.ADMIN)
        token = self.get_token("admin1", "pass123")

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {token}"
        )

        data = {
            "source_name": "Firewall",
            "event_type": "Intrusion",
            "severity": Event.SEVERITY_HIGH,
            "description": "Test intrusion"
        }

        response = self.client.post("/api/events/", data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Event.objects.count(), 1)


    def test_analyst_cannot_create_event(self):
        analyst = self.create_user("analyst1", "pass123", User.ANALYST)
        token = self.get_token("analyst1", "pass123")

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {token}"
        )

        data = {
            "source_name": "Server",
            "event_type": "Malware",
            "severity": Event.SEVERITY_HIGH,
            "description": "Test malware"
        }

        response = self.client.post("/api/events/", data, format="json")

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_alert_auto_created_for_high_severity(self):
        admin = self.create_user("admin2", "pass123", User.ADMIN)
        token = self.get_token("admin2", "pass123")

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {token}"
        )

        data = {
            "source_name": "IDS",
            "event_type": "Anomaly",
            "severity": Event.SEVERITY_CRITICAL,
            "description": "Critical anomaly detected"
        }

        response = self.client.post("/api/events/", data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Alert.objects.count(), 1)
