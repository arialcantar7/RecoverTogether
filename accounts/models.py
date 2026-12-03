from django.db import models
from django.conf import settings


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    display_name = models.CharField(max_length=100, blank=True)
    bio = models.TextField(max_length=500, blank=True)
    recovery_community = models.CharField(max_length=100, blank=True)
    show_community = models.BooleanField(default=False)
    profile_photo = models.ImageField(
        upload_to="profile_photos/",
        blank=True
    )

    def __str__(self):
        return self.user.username