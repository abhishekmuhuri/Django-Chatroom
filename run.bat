@echo off
echo Django Chatroom Setup Script (Windows)
echo ====================================

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate

REM Install requirements
echo Installing requirements...
pip install -r requirements.txt

REM Run migrations
echo Running migrations...
python manage.py makemigrations chat
python manage.py migrate

REM Ask about creating superuser
set /p create_super="Do you want to create a superuser? (y/n): "
if /i "%create_super%"=="y" (
    python manage.py createsuperuser
)

REM Ask about loading sample data
set /p load_sample="Do you want to load sample data? (y/n): "
if /i "%load_sample%"=="y" (
    python setup_sample_data.py
)

REM Run server
echo.
echo Starting Django development server...
echo Visit http://127.0.0.1:8000 in your browser
echo Press Ctrl+C to stop the server
python manage.py runserver
