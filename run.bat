@echo off
echo 🏪 Grocery Store Management System
echo ========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed or not in PATH
    echo Please install Python 3.7 or higher from https://python.org
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Install requirements
echo 📦 Installing required packages...
cd backend
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Error installing requirements
    pause
    exit /b 1
)

echo ✅ Requirements installed successfully
echo.

REM Ask about seeding database
set /p seed_choice="🌱 Do you want to seed the database with sample data? (y/n): "
if /i "%seed_choice%"=="y" (
    echo 🌱 Seeding database with sample data...
    python seed_data.py
    if errorlevel 1 (
        echo ⚠️  Warning: Database seeding failed, but continuing...
    ) else (
        echo ✅ Database seeded successfully
    )
    echo.
)

REM Start the application
echo 🚀 Starting Grocery Store Management System...
echo 📍 Application will be available at: http://localhost:5000
echo 🛑 Press Ctrl+C to stop the application
echo --------------------------------------------------
echo.

python app.py

echo.
echo 👋 Application stopped
pause
