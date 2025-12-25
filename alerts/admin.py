from django.contrib import admin
from .models import Alert

@admin.register(Alert)
class UserAdmin(admin.ModelAdmin):
    list_display = ("event", "status", "created_at")
    list_filter = ("created_at",)

