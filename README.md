# Django Chatroom Application

A minimal real-time chatroom application built with Django, Django Channels (WebSockets), and Bootstrap.

## Features
- Real-time messaging using WebSockets
- User authentication (login/signup)
- Multiple chat rooms
- Clean Bootstrap UI
- Message history persistence

## Project Structure
```
django_chatroom/
├── chatroom_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── chat/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── consumers.py
│   ├── routing.py
│   └── templates/
│       └── chat/
│           ├── index.html
│           ├── room.html
│           └── login.html
├── requirements.txt
└── manage.py
```

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

5. Run the development server:
```bash
python manage.py runserver
```

6. Visit http://127.0.0.1:8000 to use the application

## Technologies Used
- Django 4.2
- Django Channels (WebSocket support)
- Bootstrap 5
- SQLite (default database)
- Redis (for channel layer)

## Key Files Explained
- `consumers.py`: WebSocket connection handlers
- `routing.py`: WebSocket URL routing
- `models.py`: Database models for messages and rooms
- `asgi.py`: ASGI configuration for WebSocket support
