from django.urls import path
from .views import AlertListAPIView, AlertStatusUpdateAPIView

urlpatterns = [
    path("alerts/", AlertListAPIView.as_view(), name="list-alerts"),
    path("alerts/<int:pk>/status/", AlertStatusUpdateAPIView.as_view(), name="update-alert-status"),
]
