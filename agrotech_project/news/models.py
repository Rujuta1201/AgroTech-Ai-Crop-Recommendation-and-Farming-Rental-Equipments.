from django.db import models
from django.contrib.auth.models import User

class NewsPost(models.Model):
    # Updated categories as per your request
    CATEGORY_CHOICES = [
        ('disease', 'Plant Disease'),
        ('environment', 'Environment'),
        ('policy', 'Policy & Economy'),
        ('practices', 'Farming Practices'),
        ('tech', 'Agri-Tech'),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    content = models.TextField()
    image_url = models.URLField(blank=True, null=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # This ensures the latest news is always shown first
        ordering = ['-created_at']

    def __str__(self):
        return self.title