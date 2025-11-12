# Django Real-Time Chatroom Application

## 📋 Project Overview
This is a minimal yet functional real-time chatroom application built with Django and WebSockets, perfect for demonstrating your skills in entry-level intern applications. The project showcases understanding of:
- Django framework fundamentals
- Real-time communication using WebSockets (Django Channels)
- User authentication and authorization
- Database modeling with relationships
- Clean, responsive UI with Bootstrap 5
- Professional project structure and documentation

## 🚀 Key Features
- **Real-time messaging**: Instant message delivery using WebSockets
- **User authentication**: Secure login and signup system
- **Multiple chat rooms**: Create and join different topic-based rooms
- **Message persistence**: All messages are stored in the database
- **Responsive design**: Works on desktop and mobile devices
- **User presence**: Shows when users join/leave rooms
- **Admin interface**: Django admin panel for managing rooms and messages

## 🛠 Technologies Used
- **Backend**: Django 4.2, Django Channels
- **Frontend**: Bootstrap 5, JavaScript (WebSocket API)
- **Database**: SQLite (easily switchable to PostgreSQL/MySQL)
- **Real-time**: WebSockets via Django Channels
- **Optional**: Redis for production channel layer

## 📁 Project Structure
```
django_chatroom/
├── chatroom_project/          # Main project directory
│   ├── __init__.py
│   ├── settings.py           # Project settings
│   ├── settings_dev.py       # Development settings (no Redis)
│   ├── urls.py               # Main URL configuration
│   ├── asgi.py              # ASGI config for WebSockets
│   └── wsgi.py              # WSGI config
├── chat/                     # Chat application
│   ├── __init__.py
│   ├── admin.py             # Admin interface configuration
│   ├── apps.py              # App configuration
│   ├── consumers.py         # WebSocket consumers
│   ├── models.py            # Database models
│   ├── routing.py           # WebSocket routing
│   ├── urls.py              # App URL patterns
│   ├── views.py             # View functions
│   └── templates/
│       └── chat/
│           ├── base.html    # Base template
│           ├── index.html   # Room list page
│           ├── room.html    # Chat room page
│           ├── login.html   # Login page
│           └── signup.html  # Registration page
├── requirements.txt         # Python dependencies
├── manage.py               # Django management script
├── setup_sample_data.py    # Sample data generator
├── run.sh                  # Linux/Mac setup script
├── run.bat                 # Windows setup script
└── README.md               # This file
```

## ⚡ Quick Start

### Option 1: Using the Setup Script

**For Linux/Mac:**
```bash
chmod +x run.sh
./run.sh
```

**For Windows:**
```batch
run.bat
```

### Option 2: Manual Setup

1. **Create and activate virtual environment:**
```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run migrations:**
```bash
python manage.py makemigrations
python manage.py migrate
```

4. **Create a superuser (optional):**
```bash
python manage.py createsuperuser
```

5. **Load sample data (optional):**
```bash
python setup_sample_data.py
```

6. **Run the development server:**
```bash
python manage.py runserver
```

7. **Visit the application:**
Open your browser and go to `http://127.0.0.1:8000`

## 💡 Development Without Redis

If you don't have Redis installed, the project includes an in-memory channel layer configuration. You can either:
1. Use `settings_dev.py` which has the in-memory configuration
2. Uncomment the in-memory configuration in `settings.py`

To use the development settings:
```bash
python manage.py runserver --settings=chatroom_project.settings_dev
```

## 🎯 Usage Guide

1. **Sign Up**: Create a new account from the signup page
2. **Login**: Use your credentials to login
3. **Create Room**: Click "Create" to make a new chat room
4. **Join Room**: Click on any room to join it
5. **Send Messages**: Type and press Enter or click Send
6. **Real-time Chat**: Messages appear instantly for all users in the room

### Sample User Credentials
If you loaded the sample data:
- Username: `user1`, Password: `password123`
- Username: `user2`, Password: `password123`
- Username: `user3`, Password: `password123`

## 📚 Code Highlights for Interviews

### WebSocket Implementation (consumers.py)
The `ChatConsumer` class handles real-time connections:
- Manages user connections and disconnections
- Broadcasts messages to all users in a room
- Saves messages to the database
- Sends user join/leave notifications

### Database Models (models.py)
- `Room`: Represents chat rooms with relationships to users
- `Message`: Stores chat messages with foreign keys to rooms and users
- Includes helper methods like `get_last_10_messages()`

### Frontend WebSocket Integration (room.html)
- Pure JavaScript WebSocket implementation
- Dynamic message rendering
- Real-time UI updates
- Connection error handling

## 🔧 Customization Ideas

For your intern application, you could mention these potential enhancements:
1. **Private messaging**: Direct messages between users
2. **File sharing**: Upload and share images/files
3. **Message reactions**: Add emoji reactions to messages
4. **Typing indicators**: Show when users are typing
5. **Message search**: Search through message history
6. **User profiles**: Add profile pictures and bios
7. **Message encryption**: End-to-end encryption for privacy
8. **Voice/Video chat**: Integrate WebRTC for multimedia chat

## 🚀 Deployment Considerations

For production deployment, consider:
1. Use PostgreSQL or MySQL instead of SQLite
2. Install and configure Redis for channel layers
3. Use environment variables for sensitive settings
4. Configure ALLOWED_HOSTS and CORS settings
5. Set up static file serving (nginx/Apache)
6. Use HTTPS for secure WebSocket connections (wss://)
7. Implement rate limiting for messages
8. Add message moderation features

## 📝 Interview Talking Points

When discussing this project in interviews:

1. **Architecture Decision**: Explain why you chose Django Channels for real-time features over alternatives like Socket.io
2. **Security**: Mention the authentication requirements for WebSocket connections and CSRF protection
3. **Scalability**: Discuss how Redis enables horizontal scaling across multiple servers
4. **Database Design**: Explain the relationships between User, Room, and Message models
5. **User Experience**: Highlight the responsive design and real-time feedback
6. **Code Quality**: Point out the separation of concerns, clean project structure, and documentation
7. **Testing**: Mention how you would add unit tests for models/views and integration tests for WebSocket consumers

## 🤝 Contributing
This project is designed as a portfolio piece, but feel free to fork and enhance it for your own use!

## 📄 License
This project is open source and available for educational purposes.

---

**Note for Interviews**: This project demonstrates fundamental web development skills including backend development, database design, real-time communication, and frontend integration - all essential skills for a Django developer intern position.
