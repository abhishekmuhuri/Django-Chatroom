from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Room(models.Model):
    """Model representing a chat room"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='rooms_created')
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def get_last_10_messages(self):
        return self.messages.order_by('-timestamp')[:10][::-1]


class Message(models.Model):
    """Model representing a message in a chat room"""
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='messages')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    timestamp = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['timestamp']
    
    def __str__(self):
        return f'{self.user.username}: {self.content[:50]}'
