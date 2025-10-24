from django.db import models
import uuid
from django.utils import timezone
from apps.users.models import User 

# Create your models here.
class Tweet(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    content = models.CharField(max_length=280)
    created_at = models.DateTimeField(default=timezone.now)

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tweets')

    parent_tweet = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='replies')

    class Meta:
        ordering = ['-created_at']

    def __str__ (self):
        return f"Tweet by {self.user.username} at {self.created_at}"

class Media(models.Model):
    class MediaType(models.TextChoices):
        IMAGE = 'IMAGE', 'Image'
        VIDEO = 'VIDEO', "Video"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    file = models.FileField(upload_to='tweet_media/')
    media_type = models.CharField(max_length=10, choices=MediaType.choices, default=MediaType.IMAGE)
    tweet = models.ForeignKey(Tweet, on_delete=models.CASCADE, related_name='media')

    @property
    def fileurl(self):
        if self.file:
            return self.file.url
        return ""
    
    def __str__ (self):
        return f"Media {self.media_type} for Tweet ID {self.tweet.id}"

class Comment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    content = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    tweet = models.ForeignKey(Tweet, on_delete=models.CASCADE, related_name='comments')

    class Meta:
        ordering = ['-created_at']

    def __str__ (self):
        return f"Comment by {self.user.username} on Tweet ID {self.tweet.id}"

class Like(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(default=timezone.now)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
    tweet = models.ForeignKey(Tweet, on_delete=models.CASCADE, related_name='likes')

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'tweet'], name='unique_like')
        ]
        ordering = ['-created_at']

    def __str__ (self):
        return f"Like by {self.user.username}, on Tweet {self.tweet.id}"


    