from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib import messages
from django.db import IntegrityError
from .models import Room, Message


def index(request):
    """Display list of available chat rooms"""
    rooms = Room.objects.all()
    return render(request, 'chat/index.html', {'rooms': rooms})


@login_required
def room(request, room_name):
    """Display a specific chat room"""
    room_obj = get_object_or_404(Room, name=room_name)
    # Use a distinct context name so we don't shadow the "messages"
    # context provided by Django's messages framework (used in base.html).
    chat_messages = room_obj.get_last_10_messages()
    return render(request, 'chat/room.html', {
        'room': room_obj,
        'room_name': room_name,
        'chat_messages': chat_messages,
        'username': request.user.username,
    })


@login_required
def create_room(request):
    """Create a new chat room"""
    if request.method == 'POST':
        room_name = request.POST.get('room_name', '').strip()
        description = request.POST.get('description', '').strip()
        
        if room_name:
            try:
                room = Room.objects.create(
                    name=room_name,
                    description=description,
                    created_by=request.user
                )
                messages.success(request, f'Room "{room_name}" created successfully!')
                return redirect('room', room_name=room_name)
            except IntegrityError:
                messages.error(request, f'Room "{room_name}" already exists!')
        else:
            messages.error(request, 'Room name cannot be empty!')
    
    return redirect('index')


def signup(request):
    """Handle user registration"""
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        password2 = request.POST.get('password2', '').strip()
        
        if not username or not password:
            messages.error(request, 'Username and password are required!')
            return render(request, 'chat/signup.html')
        
        if password != password2:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'chat/signup.html')
        
        if len(password) < 6:
            messages.error(request, 'Password must be at least 6 characters!')
            return render(request, 'chat/signup.html')
        
        try:
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('index')
        except IntegrityError:
            messages.error(request, 'Username already exists!')
    
    return render(request, 'chat/signup.html')
