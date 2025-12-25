from django.contrib import admin
from .models import Event

@admin.register(Event)
class UserAdmin(admin.ModelAdmin):
    list_display = ("severity", "event_type", "description")
    list_filter = ("severity",)

