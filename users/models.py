from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
import random, string


class User(AbstractUser):
    class Roles(models.TextChoices):
        ADMIN = 'admin', 'Admin'
        OWNER = 'owner', 'Owner'
        WAITER = 'waiter', 'Waiter'

    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.WAITER)
    phone_number = models.CharField(max_length=20, unique=True)
    is_senior_waiter = models.BooleanField(default=False)

    daily_code = models.CharField(max_length=6, blank=True, null=True)
    code_generated_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.username or self.phone_number} ({self.get_role_display()})"

    def verify_code(self, code):
        return self.daily_code == code