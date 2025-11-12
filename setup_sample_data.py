#!/usr/bin/env python
"""
Setup script to initialize the database with sample data
Run this after migrations: python setup_sample_data.py
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chatroom_project.settings')
django.setup()

from django.contrib.auth.models import User
from chat.models import Room, Message

def create_sample_data():
    print("Creating sample data...")
    
    # Create sample users
    users = []
    for i in range(1, 4):
        username = f'user{i}'
        try:
            user = User.objects.create_user(
                username=username,
                password='password123',
                email=f'{username}@example.com'
            )
            users.append(user)
            print(f"Created user: {username}")
        except:
            user = User.objects.get(username=username)
            users.append(user)
            print(f"User already exists: {username}")
    
    # Create sample rooms
    room_data = [
        ('general', 'General discussion room for all topics'),
        ('tech', 'Technology and programming discussions'),
        ('random', 'Random conversations and fun'),
    ]
    
    rooms = []
    for room_name, description in room_data:
        try:
            room = Room.objects.create(
                name=room_name,
                description=description,
                created_by=users[0]
            )
            rooms.append(room)
            print(f"Created room: {room_name}")
        except:
            room = Room.objects.get(name=room_name)
            rooms.append(room)
            print(f"Room already exists: {room_name}")
    
    # Create sample messages
    sample_messages = [
        ("Hello everyone!", users[0], rooms[0]),
        ("Hey there! How's it going?", users[1], rooms[0]),
        ("Welcome to the chat!", users[2], rooms[0]),
        ("Anyone working on Django projects?", users[0], rooms[1]),
        ("Yes! Building a REST API", users[1], rooms[1]),
    ]
    
    for content, user, room in sample_messages:
        Message.objects.create(
            content=content,
            user=user,
            room=room
        )
    
    print("\nSample data created successfully!")
    print("\nYou can login with these credentials:")
    print("Username: user1, Password: password123")
    print("Username: user2, Password: password123")
    print("Username: user3, Password: password123")
    print("\nOr create your own account through the signup page.")

if __name__ == '__main__':
    create_sample_data()
