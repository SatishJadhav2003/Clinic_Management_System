#!/usr/bin/env python3

"""
Clinic Management System - Health Check Script
Verifies that everything is properly set up
"""

import os
import sys
import sqlite3
import subprocess

def check_python_version():
    """Check Python version"""
    print("\n🐍 Python Version Check")
    print("-" * 40)
    version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    if sys.version_info >= (3, 8):
        print(f"✅ Python {version} - OK")
        return True
    else:
        print(f"❌ Python {version} - Need 3.8+")
        return False

def check_flask_installation():
    """Check if Flask is installed"""
    print("\n📦 Flask Installation Check")
    print("-" * 40)
    try:
        import flask
        print(f"✅ Flask {flask.__version__} - OK")
        return True
    except ImportError:
        print("❌ Flask not installed")
        print("   Run: pip install flask")
        return False

def check_database():
    """Check if database exists and is valid"""
    print("\n🗄️  Database Check")
    print("-" * 40)

    if not os.path.exists('clinic.db'):
        print("❌ Database not found (clinic.db)")
        print("   Run: python init_db.py")
        return False

    try:
        conn = sqlite3.connect('clinic.db')
        cursor = conn.cursor()

        # Check all tables exist
        tables = ['users', 'appointments', 'reports', 'bills']
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        existing_tables = [row[0] for row in cursor.fetchall()]

        missing = [t for t in tables if t not in existing_tables]

        if missing:
            print(f"❌ Missing tables: {', '.join(missing)}")
            print("   Run: python init_db.py")
            conn.close()
            return False

        # Count records
        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]

        print(f"✅ Database is valid")
        print(f"   Tables: {', '.join(tables)}")
        print(f"   Users: {user_count}")

        conn.close()
        return True
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False

def check_file_structure():
    """Check required files exist"""
    print("\n📁 File Structure Check")
    print("-" * 40)

    required_files = {
        'Frontend': [
            '../UI/index.html',
            '../UI/login.html',
            '../UI/register.html',
            '../UI/patient_dashboard.html',
            '../UI/doctor_dashboard.html',
            '../UI/css/style.css',
            '../UI/js/script.js'
        ],
        'Backend': [
            'app.py',
            'db.py',
            'models.sql',
            'init_db.py',
            'insert_sample_data.py',
            'requirements.txt'
        ]
    }

    all_good = True

    for category, files in required_files.items():
        print(f"\n{category}:")
        for file in files:
            if os.path.exists(file):
                print(f"  ✅ {os.path.basename(file)}")
            else:
                print(f"  ❌ {file} - NOT FOUND")
                all_good = False

    return all_good

def check_ports():
    """Check if ports are available"""
    print("\n🔌 Port Availability Check")
    print("-" * 40)

    import socket

    ports = {5000: 'Flask Backend', 8000: 'Frontend Server'}
    all_available = True

    for port, name in ports.items():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('localhost', port))
        sock.close()

        if result == 0:
            print(f"⚠️  Port {port} ({name}) - IN USE")
            all_available = False
        else:
            print(f"✅ Port {port} ({name}) - Available")

    return all_available

def print_summary(results):
    """Print summary of checks"""
    print("\n" + "=" * 50)
    print("HEALTH CHECK SUMMARY")
    print("=" * 50)

    all_pass = all(results.values())

    for check, passed in results.items():
        status = "✅" if passed else "❌"
        print(f"{status} {check}")

    print("=" * 50)

    if all_pass:
        print("\n✅ All checks passed! You're ready to go.")
        print("\nNext steps:")
        print("1. Run: python app.py (in API folder)")
        print("2. Open another terminal")
        print("3. Run: cd UI && python -m http.server 8000")
        print("4. Visit: http://localhost:8000")
    else:
        print("\n❌ Some checks failed. Fix issues above.")
        print("\nCommon fixes:")
        print("- Install Flask: pip install flask")
        print("- Create database: python init_db.py")
        print("- Check file paths and permissions")

def main():
    print("\n" + "=" * 50)
    print("🏥 CLINIC MANAGEMENT SYSTEM - HEALTH CHECK")
    print("=" * 50)

    # Change to API directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    results = {
        'Python Version': check_python_version(),
        'Flask Installation': check_flask_installation(),
        'File Structure': check_file_structure(),
        'Database': check_database(),
        'Port Availability': check_ports(),
    }

    print_summary(results)

if __name__ == '__main__':
    main()
