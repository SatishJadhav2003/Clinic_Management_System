#!/usr/bin/env python3

"""
Database initialization script for Clinic Management System
Run this before starting the Flask app for the first time
"""

from db import init_db
import os

def main():
    print("=" * 50)
    print("Clinic Management System - Database Setup")
    print("=" * 50)

    # Check if database already exists
    if os.path.exists('clinic.db'):
        print("\n⚠️  Database 'clinic.db' already exists!")
        response = input("Do you want to recreate it? (yes/no): ").strip().lower()
        if response == 'yes':
            os.remove('clinic.db')
            print("Old database deleted.")
        else:
            print("Setup cancelled.")
            return

    print("\nInitializing database...")
    try:
        init_db()
        print("✅ Database initialized successfully!")
        print("\nDatabase created with tables:")
        print("  - users")
        print("  - appointments")
        print("  - reports")
        print("  - bills")
        print("\n✅ Ready to start the Flask app!")
        print("\nNext step: Run 'python app.py' to start the backend server")
    except Exception as e:
        print(f"❌ Error initializing database: {e}")

if __name__ == '__main__':
    main()
