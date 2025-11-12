#!/bin/bash
# Simple script to run the Django chatroom application

echo "Django Chatroom Setup Script"
echo "============================"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt

# Run migrations
echo "Running migrations..."
python manage.py makemigrations chat
python manage.py migrate

# Create superuser if needed
echo ""
read -p "Do you want to create a superuser? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python manage.py createsuperuser
fi

# Load sample data
echo ""
read -p "Do you want to load sample data? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python setup_sample_data.py
fi

# Run server
echo ""
echo "Starting Django development server..."
echo "Visit http://127.0.0.1:8000 in your browser"
echo "Press Ctrl+C to stop the server"
python manage.py runserver
