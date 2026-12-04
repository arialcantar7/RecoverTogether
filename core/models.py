from django.db import models
from django.conf import settings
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
class Post(models.Model):
    CATEGORY_CHOICES = [
        ('broken_bones', 'Broken Bones'),
        ('sports', 'Sports Injuries'),
        ('sprains', 'Sprains'),
        ('surgery', 'Surgery Recovery'),
        ('muscle', 'Muscle Injuries'),
        ('supporting', 'Supporting Someone'),
        ('general', 'General Recovery'),
        ('chronic_pain', 'Chronic Pain'),
        ('physical_therapy', 'Physical Therapy'),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='posts'
    )
    category = models.CharField(
        max_length=30, choices=CATEGORY_CHOICES, default='general'
    )
    content = models.TextField(max_length=2000)
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(
        User, related_name='liked_posts', blank=True
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Post by {self.user.username}"


class Comment(models.Model):
    post = models.ForeignKey(
        Post, on_delete=models.CASCADE, related_name='comments'
    )
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='comments'
    )
    content = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user.username}"


class JournalEntry(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='journal_entries'
    )
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.user.username}"

class EmergencyContact(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="emergency_contact"
    )
    name = models.CharField(max_length=100)
    relationship = models.CharField(max_length=100)
    phone = models.CharField(max_length=25)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.name

class CommunityMembership(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="community_memberships"
    )

    category = models.CharField(
        max_length=30,
        choices=Post.CATEGORY_CHOICES
    )

    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "category"],
                name="unique_community_membership"
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.category}"