#!/usr/bin/env python3
"""
Setup script for the E-Commerce Flask Application
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    try:
        print("Installing required packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("✗ Failed to install requirements")
        return False

def setup_database():
    """Initialize the database"""
    try:
        print("Setting up database...")
        from app import init_db
        init_db()
        print("✓ Database initialized successfully!")
        return True
    except Exception as e:
        print(f"✗ Failed to setup database: {e}")
        return False

def main():
    """Main setup function"""
    print("=== E-Commerce Flask App Setup ===")
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("✗ Python 3.7 or higher is required")
        sys.exit(1)
    
    print(f"✓ Python {sys.version.split()[0]} detected")
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Setup database
    if not setup_database():
        sys.exit(1)
    
    print("\n=== Setup Complete! ===")
    print("To run the application:")
    print("  python app.py")
    print("  or")
    print("  python run.py")
    print("\nRegister as Customer or Seller to get started")
    print("\nAccess at: http://localhost:5000")

if __name__ == '__main__':
    main()