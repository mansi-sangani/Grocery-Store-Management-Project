#!/usr/bin/env python3
"""
Grocery Store Management System - Startup Script
This script initializes the database and starts the Flask application.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.7 or higher"""
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_requirements():
    """Install required packages"""
    requirements_file = Path("backend/requirements.txt")
    if not requirements_file.exists():
        print("❌ Error: requirements.txt not found")
        return False
    
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", str(requirements_file)])
        print("✅ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False

def seed_database():
    """Seed the database with sample data"""
    print("🌱 Seeding database with sample data...")
    try:
        # Change to backend directory
        os.chdir("backend")
        subprocess.check_call([sys.executable, "seed_data.py"])
        print("✅ Database seeded successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error seeding database: {e}")
        return False
    except FileNotFoundError:
        print("❌ Error: seed_data.py not found")
        return False
    finally:
        # Change back to root directory
        os.chdir("..")

def start_application():
    """Start the Flask application"""
    print("🚀 Starting Grocery Store Management System...")
    print("📍 Application will be available at: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the application")
    print("-" * 50)
    
    try:
        # Change to backend directory
        os.chdir("backend")
        subprocess.check_call([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting application: {e}")
    except FileNotFoundError:
        print("❌ Error: app.py not found")
    finally:
        # Change back to root directory
        os.chdir("..")

def main():
    """Main function to run the application"""
    print("🏪 Grocery Store Management System")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Ask user if they want to seed the database
    seed_choice = input("\n🌱 Do you want to seed the database with sample data? (y/n): ").lower().strip()
    if seed_choice in ['y', 'yes']:
        if not seed_database():
            print("⚠️  Warning: Database seeding failed, but continuing...")
    
    # Start the application
    start_application()

if __name__ == "__main__":
    main()
