from rest_framework import serializers
from .models import Alert

class AlertSerializer(serializers.ModelSerializer):
    event_source = serializers.CharField(
        source="event.source_name", read_only=True
    )
    event_type = serializers.CharField(
        source="event.event_type", read_only=True
    )
    event_severity = serializers.IntegerField(
        source="event.severity", read_only=True
    )

    class Meta:
        model = Alert
        fields = [
            "id",
            "event",
            "event_source",
            "event_type",
            "event_severity",
            "status",
            "created_at",
        ]
        read_only_fields = ["id", "event", "created_at"]
