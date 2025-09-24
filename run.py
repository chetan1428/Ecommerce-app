#!/usr/bin/env python3
"""
Simple run script for the E-Commerce Flask Application
"""

import os
import sys

def main():
    """Run the Flask application"""
    try:
        # Import and run the app
        from app import app, init_db
        
        print("Initializing database...")
        init_db()
        
        print("Starting Flask E-Commerce Application...")
        print("Access the application at: http://localhost:5000")
        print("Register as Customer or Seller to get started")
        print("Press Ctrl+C to stop the server")
        
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print(f"Error importing modules: {e}")
        print("Please install requirements: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()