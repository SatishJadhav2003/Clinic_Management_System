#!/usr/bin/env python3

"""
Sample data insertion script for Clinic Management System
Useful for testing the application
"""

from db import execute_update, get_db
import os

def insert_sample_data():
    print("=" * 50)
    print("Inserting Sample Data...")
    print("=" * 50)

    # Check if database exists
    if not os.path.exists('clinic.db'):
        print("❌ Database not found! Run init_db.py first")
        return

    try:
        # Insert sample patients
        print("\n📝 Inserting sample patients...")
        patients = [
            ("John Doe", "john@example.com", "1234", "patient", "9876543210"),
            ("Alice Smith", "alice@example.com", "1234", "patient", "9123456789"),
            ("Bob Wilson", "bob@example.com", "1234", "patient", "9988776655"),
        ]

        for name, email, password, role, mobile in patients:
            try:
                execute_update(
                    'INSERT INTO users (name, email, password, role, mobile) VALUES (?, ?, ?, ?, ?)',
                    (name, email, password, role, mobile)
                )
                print(f"  ✓ {name} ({email})")
            except Exception as e:
                print(f"  ⚠ {name} - {str(e)}")

        # Insert sample doctors
        print("\n👨‍⚕️  Inserting sample doctors...")
        doctors = [
            ("Dr. Sarah Johnson", "sarah@example.com", "1234", "doctor", "9111222333"),
            ("Dr. Mike Brown", "mike@example.com", "1234", "doctor", "9222333444"),
            ("Dr. Emily Davis", "emily@example.com", "1234", "doctor", "9333444555"),
        ]

        for name, email, password, role, mobile in doctors:
            try:
                execute_update(
                    'INSERT INTO users (name, email, password, role, mobile) VALUES (?, ?, ?, ?, ?)',
                    (name, email, password, role, mobile)
                )
                print(f"  ✓ {name} ({email})")
            except Exception as e:
                print(f"  ⚠ {name} - {str(e)}")

        # Insert sample appointments
        print("\n📅 Inserting sample appointments...")
        appointments = [
            (1, 1, "Headache", "2026-04-20 10:30:00", "pending"),
            (2, 2, "Fever", "2026-04-21 14:00:00", "completed"),
            (3, 1, "Back Pain", "2026-04-22 11:00:00", "pending"),
        ]

        for patient_id, doctor_id, disease, date, status in appointments:
            try:
                execute_update(
                    'INSERT INTO appointments (patient_id, doctor_id, disease, appointment_date, status) VALUES (?, ?, ?, ?, ?)',
                    (patient_id, doctor_id, disease, date, status)
                )
                print(f"  ✓ Appointment for patient {patient_id}")
            except Exception as e:
                print(f"  ⚠ Appointment failed - {str(e)}")

        # Insert sample reports
        print("\n📋 Inserting sample reports...")
        reports = [
            (1, 1, "Headache Analysis", "Patient reports chronic headaches. Recommended pain management and rest."),
            (2, 2, "Fever Report", "Fever resolved. Advised to continue medication for 3 more days."),
        ]

        for patient_id, doctor_id, title, description in reports:
            try:
                execute_update(
                    'INSERT INTO reports (patient_id, doctor_id, title, description) VALUES (?, ?, ?, ?)',
                    (patient_id, doctor_id, title, description)
                )
                print(f"  ✓ Report: {title}")
            except Exception as e:
                print(f"  ⚠ Report failed - {str(e)}")

        # Insert sample bills
        print("\n💳 Inserting sample bills...")
        bills = [
            (1, 1, 500.00, "Consultation fee + Medicine"),
            (2, 2, 1200.00, "Doctor visit + Blood test"),
            (3, 1, 300.00, "Follow-up consultation"),
        ]

        for patient_id, doctor_id, amount, description in bills:
            try:
                execute_update(
                    'INSERT INTO bills (patient_id, doctor_id, amount, description) VALUES (?, ?, ?, ?)',
                    (patient_id, doctor_id, amount, description)
                )
                print(f"  ✓ Bill: ₹{amount} - {description}")
            except Exception as e:
                print(f"  ⚠ Bill failed - {str(e)}")

        print("\n" + "=" * 50)
        print("✅ Sample data inserted successfully!")
        print("=" * 50)
        print("\n📝 Test Accounts:")
        print("  Patient: john@example.com / 1234")
        print("  Patient: alice@example.com / 1234")
        print("  Patient: bob@example.com / 1234")
        print("  Doctor:  sarah@example.com / 1234")
        print("  Doctor:  mike@example.com / 1234")
        print("  Doctor:  emily@example.com / 1234")
        print("\n💡 Tip: Use these accounts to test the application!")

    except Exception as e:
        print(f"❌ Error inserting data: {e}")

if __name__ == '__main__':
    insert_sample_data()
