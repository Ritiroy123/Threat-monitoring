from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ADMIN = 1
    ANALYST = 2

    ROLE_CHOICES = (
        (ADMIN, "Admin"),
        (ANALYST, "Analyst"),
    )

    role = models.PositiveSmallIntegerField(
        choices=ROLE_CHOICES,
        default=ANALYST
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

