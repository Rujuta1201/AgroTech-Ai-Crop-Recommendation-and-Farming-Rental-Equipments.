from django.db import models
from django.contrib.auth.models import User

class SavedItem(models.Model):
    # Change 'on_python' to 'on_delete'
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="saved_items")
    title = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    link = models.CharField(max_length=500, blank=True)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.user.username})"