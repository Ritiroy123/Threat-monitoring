from rest_framework.generics import ListAPIView, UpdateAPIView
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from rest_framework.response import Response
from .models import Alert
from .serializers import AlertSerializer
from users.permissions import IsAdmin, IsAdminOrAnalyst
from threat_monitoring.utils import success_response, error_response
import logging
logger = logging.getLogger(__name__)

class AlertListAPIView(ListAPIView):
    serializer_class = AlertSerializer
    permission_classes = [IsAdminOrAnalyst]

    def get_queryset(self):
        queryset = Alert.objects.select_related("event").all()

        severity = self.request.query_params.get("severity")
        status_param = self.request.query_params.get("status")

        if severity:
            queryset = queryset.filter(event__severity=severity)

        if status_param:
            queryset = queryset.filter(status=status_param)

        return queryset.order_by("-created_at")


class AlertStatusUpdateAPIView(UpdateAPIView):
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    permission_classes = [IsAdmin]
    http_method_names = ["patch"]

    def patch(self, request, *args, **kwargs):
        alert = self.get_object()

        # store old status BEFORE updating
        old_status = alert.status

        status_value = request.data.get("status")

        if status_value not in [
            Alert.STATUS_OPEN,
            Alert.STATUS_ACKNOWLEDGED,
            Alert.STATUS_RESOLVED,
        ]:
            return Response(
                error_response(
                    "Invalid status value",
                    {"allowed": [1, 2, 3]}
                ),
                status=400
            )

        alert.status = status_value
        alert.save()

        logger.info(
            f"Alert updated | alert_id={alert.id} | "
            f"user={request.user.username} | "
            f"{old_status} → {alert.status}"
        )

        return Response(
            success_response("Alert status updated successfully"),
            status=200
        )
