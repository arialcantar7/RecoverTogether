
from django.db import models
from django.contrib.auth.models import User


class Activity(models.Model):

    CATEGORY_CHOICES = [
        ('doctor', 'Doctor Appointment'),
        ('dentist', 'Dentist Appointment'),
        ('therapy', 'Physical Therapy'),
        ('medical', 'Other Medical Appointment'),
        ('recovery', 'Recovery Activity'),
        ('community', 'Community Event'),
        ('personal', 'Personal'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='activities'
    )

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='recovery'
    )

    description = models.TextField(blank=True)

    location = models.CharField(max_length=255, blank=True)

    start_time = models.DateTimeField()

    end_time = models.DateTimeField(
        null=True,
        blank=True
    )

    reminder_at = models.DateTimeField(
        null=True,
        blank=True
    )

    is_completed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.user.username}"

    class Meta:
        ordering = ['start_time']
