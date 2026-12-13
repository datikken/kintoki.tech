from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model (AUTH_USER_MODEL = "users.User")."""

    phone = models.CharField(max_length=32, blank=True)
    email_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username
