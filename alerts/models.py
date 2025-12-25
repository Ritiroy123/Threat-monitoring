from django.db import models
from events.models import Event

class Alert(models.Model):
    STATUS_OPEN = 1
    STATUS_ACKNOWLEDGED = 2
    STATUS_RESOLVED = 3

    STATUS_CHOICES = (
        (STATUS_OPEN, "Open"),
        (STATUS_ACKNOWLEDGED, "Acknowledged"),
        (STATUS_RESOLVED, "Resolved"),
    )

    event = models.OneToOneField(
        Event,
        on_delete=models.CASCADE,
        related_name="alert"
    )
    status = models.PositiveSmallIntegerField(
        choices=STATUS_CHOICES,
        default=STATUS_OPEN
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Alert for Event {self.event.id}"
