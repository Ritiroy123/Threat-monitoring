from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Event
from .serializers import EventSerializer
from alerts.models import Alert
from users.permissions import IsAdmin
from threat_monitoring.utils import success_response
import logging
logger = logging.getLogger(__name__)




class EventCreateAPIView(APIView):
    permission_classes = [IsAdmin]

    def post(self, request):
        serializer = EventSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        event = serializer.save()
        logger.info(
            f"Event created by user={request.user.username}, severity={event.severity}"
        )

        #  Auto-generate alert for High / Critical severity
        if event.severity in [Event.SEVERITY_HIGH, Event.SEVERITY_CRITICAL]:
            Alert.objects.create(event=event)

        return Response(
            success_response(
                "Event ingested successfully",
                serializer.data
            ),
            status=201
        )
