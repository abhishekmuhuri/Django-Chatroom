@echo off
echo Fixing Redis Connection Error for Django Chatroom
echo =================================================
echo.

echo This script will configure your project to work without Redis.
echo.

REM Activate virtual environment
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate
) else (
    echo Virtual environment not found! Please create it first.
    pause
    exit /b
)

REM Install simplified requirements without Redis
echo Installing simplified requirements (without Redis)...
pip uninstall -y channels-redis redis
pip install -r requirements_simple.txt

echo.
echo Fix applied! The project is now configured to use in-memory channels.
echo.
echo IMPORTANT: The in-memory channel layer works great for development!
echo However, it has one limitation: messages only work within the same server process.
echo For production, you'll want to install Redis later.
echo.
echo Starting the server now...
echo.
python manage.py runserver
