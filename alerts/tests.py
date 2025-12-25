from rest_framework.test import APITestCase
from rest_framework import status
from users.models import User
from events.models import Event
from alerts.models import Alert


class AlertAPITests(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_user(
            username="admin",
            password="pass123",
            role=User.ADMIN
        )
        self.analyst = User.objects.create_user(
            username="analyst",
            password="pass123",
            role=User.ANALYST
        )

        self.event = Event.objects.create(
            source_name="Firewall",
            event_type="Intrusion",
            severity=Event.SEVERITY_HIGH,
            description="Test"
        )

        self.alert = Alert.objects.create(event=self.event)

    def get_token(self, username, password):
        response = self.client.post(
            "/api/auth/login/",
            {"username": username, "password": password},
            format="json"
        )
        return response.data["access"]


    def test_admin_can_update_alert_status(self):
        token = self.get_token("admin", "pass123")
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {token}"
        )

        response = self.client.patch(
            f"/api/alerts/{self.alert.id}/status/",
            {"status": Alert.STATUS_ACKNOWLEDGED},
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)


    def test_analyst_cannot_update_alert_status(self):
        token = self.get_token("analyst", "pass123")
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {token}"
        )

        response = self.client.patch(
            f"/api/alerts/{self.alert.id}/status/",
            {"status": Alert.STATUS_RESOLVED},
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

