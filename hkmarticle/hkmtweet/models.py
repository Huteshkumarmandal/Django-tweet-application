from django.db import models
from django.contrib.auth.models import User # Importing User model to link tweets to users

# Create your models here.

class Tweet(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # Link to User model
    text = models.TextField(max_length=500)  # text of the tweet
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)  # Optional photo for the tweet
    created_at = models.DateTimeField(auto_now_add=True)  # Timestamp when the tweet was created
    updated_at = models.DateTimeField(auto_now=True)  # Timestamp when the tweet was last updated

    def __str__(self):
        return f"{self.user.username}: {self.text[:20]}..."  # Display username and first 20 characters of the tweet content
