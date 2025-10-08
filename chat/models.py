from django.db import models
from participants.models import Participant


class Message(models.Model):
    participant = models.ForeignKey(Participant, on_delete=models.CASCADE, related_name='messages')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.participant.name}: {self.content[:50]}"


class Photo(models.Model):
    participant = models.ForeignKey(Participant, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to='birthday_photos/')
    caption = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Photo by {self.participant.name} at {self.created_at}"
