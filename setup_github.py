#!/usr/bin/env python3
"""
GitHub Setup Script for Grocery Store Management System
This script helps initialize a Git repository and prepare it for GitHub.
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error during {description}: {e.stderr}")
        return False

def check_git_installed():
    """Check if Git is installed"""
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def main():
    print("🚀 Setting up GitHub repository for Grocery Store Management System")
    print("=" * 60)
    
    # Check if Git is installed
    if not check_git_installed():
        print("❌ Git is not installed. Please install Git first:")
        print("   - Windows: https://git-scm.com/download/win")
        print("   - macOS: https://git-scm.com/download/mac")
        print("   - Linux: sudo apt-get install git")
        return
    
    # Check if we're in the right directory
    if not os.path.exists("backend/app.py"):
        print("❌ Please run this script from the project root directory")
        return
    
    # Initialize Git repository
    if not os.path.exists(".git"):
        if not run_command("git init", "Initializing Git repository"):
            return
    else:
        print("✅ Git repository already initialized")
    
    # Add all files
    if not run_command("git add .", "Adding files to Git"):
        return
    
    # Check if there are changes to commit
    try:
        result = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
        if not result.stdout.strip():
            print("ℹ️  No changes to commit")
        else:
            # Make initial commit
            if not run_command('git commit -m "Initial commit: Grocery Store Management System"', "Making initial commit"):
                return
    except subprocess.CalledProcessError:
        print("❌ Error checking Git status")
        return
    
    print("\n🎉 Git repository setup completed!")
    print("\n📋 Next steps to push to GitHub:")
    print("1. Go to https://github.com and create a new repository")
    print("2. Copy the repository URL (e.g., https://github.com/username/grocery-store-management.git)")
    print("3. Run these commands:")
    print("   git remote add origin <your-repository-url>")
    print("   git branch -M main")
    print("   git push -u origin main")
    print("\n💡 Or use the GitHub CLI if you have it installed:")
    print("   gh repo create grocery-store-management --public --source=. --remote=origin --push")

if __name__ == "__main__":
    main()
