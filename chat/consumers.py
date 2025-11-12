import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth.models import User
from .models import Room, Message


class ChatConsumer(AsyncWebsocketConsumer):
    """WebSocket consumer for handling real-time chat messages"""
    
    async def connect(self):
        """Handle WebSocket connection"""
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'chat_{self.room_name}'
        self.user = self.scope["user"]
        
        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
        
        # Send connection message
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'user_join',
                'username': self.user.username,
            }
        )
    
    async def disconnect(self, close_code):
        """Handle WebSocket disconnection"""
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
        
        # Send disconnection message
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'user_leave',
                'username': self.user.username,
            }
        )
    
    async def receive(self, text_data):
        """Receive message from WebSocket"""
        text_data_json = json.loads(text_data)
        message = text_data_json['message']
        username = self.user.username
        
        # Save message to database
        await self.save_message(username, self.room_name, message)
        
        # Send message to room group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'username': username,
            }
        )
    
    async def chat_message(self, event):
        """Send message to WebSocket"""
        message = event['message']
        username = event['username']
        
        await self.send(text_data=json.dumps({
            'type': 'message',
            'message': message,
            'username': username,
        }))
    
    async def user_join(self, event):
        """Notify when user joins"""
        username = event['username']
        
        await self.send(text_data=json.dumps({
            'type': 'user_join',
            'message': f'{username} has joined the chat',
        }))
    
    async def user_leave(self, event):
        """Notify when user leaves"""
        username = event['username']
        
        await self.send(text_data=json.dumps({
            'type': 'user_leave',
            'message': f'{username} has left the chat',
        }))
    
    @database_sync_to_async
    def save_message(self, username, room_name, message):
        """Save message to database"""
        user = User.objects.get(username=username)
        room = Room.objects.get(name=room_name)
        Message.objects.create(user=user, room=room, content=message)
