from flask import Flask, request, jsonify, session
from flask_cors import CORS
from db import init_db, execute_query, execute_update
import os
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = 'clinic_secret_key_123'  # Simple secret key for sessions

# Enable CORS with proper configuration for localhost
CORS(app,
     origins=["http://localhost:8000", "http://localhost", "http://127.0.0.1:8000"],
     supports_credentials=True,
     allow_headers=["Content-Type"],
     methods=["GET", "POST", "OPTIONS"])

# Initialize database on startup
if not os.path.exists('clinic.db'):
    init_db()

# ==================== HELPER FUNCTIONS ====================

def get_user_from_session():
    """Get current logged-in user from session"""
    user_id = session.get('user_id')
    if not user_id:
        return None
    user = execute_query('SELECT * FROM users WHERE id = ?', (user_id,), fetch_one=True)
    return dict(user) if user else None

def hash_password(password):
    """Simple password hashing (not production-safe, for learning only)"""
    return password  # For demo purposes - use proper hashing in production

# ==================== AUTH ENDPOINTS ====================

@app.route('/register', methods=['POST'])
def register():
    """Register new user (patient or doctor)"""
    data = request.get_json()

    # Validate input
    if not all(k in data for k in ['name', 'email', 'password', 'role', 'mobile']):
        return jsonify({'error': 'Missing required fields'}), 400

    if data['role'] not in ['patient', 'doctor']:
        return jsonify({'error': 'Invalid role'}), 400

    # Check if email already exists
    existing = execute_query('SELECT id FROM users WHERE email = ?', (data['email'],), fetch_one=True)
    if existing:
        return jsonify({'error': 'Email already registered'}), 400

    # Insert new user
    try:
        execute_update(
            'INSERT INTO users (name, email, password, role, mobile) VALUES (?, ?, ?, ?, ?)',
            (data['name'], data['email'], hash_password(data['password']), data['role'], data['mobile'])
        )
        return jsonify({'success': True, 'message': 'Registration successful'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/login', methods=['POST'])
def login():
    """Login user"""
    data = request.get_json()

    if not all(k in data for k in ['email', 'password']):
        return jsonify({'error': 'Missing email or password'}), 400

    # Find user
    user = execute_query('SELECT * FROM users WHERE email = ?', (data['email'],), fetch_one=True)

    if not user or user['password'] != hash_password(data['password']):
        return jsonify({'error': 'Invalid credentials'}), 401

    # Set session
    user_dict = dict(user)
    session['user_id'] = user_dict['id']
    session['user_role'] = user_dict['role']
    session['user_name'] = user_dict['name']

    return jsonify({
        'success': True,
        'role': user_dict['role'],
        'name': user_dict['name']
    }), 200

@app.route('/logout', methods=['POST'])
def logout():
    """Logout user"""
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out'}), 200

# ==================== PATIENT ENDPOINTS ====================

@app.route('/book_appointment', methods=['POST'])
def book_appointment():
    """Patient books an appointment"""
    if not session.get('user_id'):
        return jsonify({'error': 'Not logged in'}), 401

    data = request.get_json()
    if not all(k in data for k in ['disease', 'doctor_id', 'appointment_date']):
        return jsonify({'error': 'Missing required fields'}), 400

    try:
        execute_update(
            'INSERT INTO appointments (patient_id, doctor_id, disease, appointment_date, status) VALUES (?, ?, ?, ?, ?)',
            (session['user_id'], data['doctor_id'], data['disease'], data['appointment_date'], 'pending')
        )
        return jsonify({'success': True, 'message': 'Appointment booked'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/patient_bills', methods=['GET'])
def patient_bills():
    """Get bills for logged-in patient"""
    if not session.get('user_id'):
        return jsonify({'error': 'Not logged in'}), 401

    bills = execute_query(
        'SELECT * FROM bills WHERE patient_id = ? ORDER BY created_at DESC',
        (session['user_id'],)
    )
    return jsonify([dict(bill) for bill in bills]), 200

@app.route('/patient_reports', methods=['GET'])
def patient_reports():
    """Get reports for logged-in patient"""
    if not session.get('user_id'):
        return jsonify({'error': 'Not logged in'}), 401

    reports = execute_query(
        'SELECT * FROM reports WHERE patient_id = ? ORDER BY created_at DESC',
        (session['user_id'],)
    )
    return jsonify([dict(report) for report in reports]), 200

# ==================== DOCTOR ENDPOINTS ====================

@app.route('/patients', methods=['GET'])
def get_patients():
    """Get list of all patients (for doctor)"""
    if not session.get('user_id') or session.get('user_role') != 'doctor':
        return jsonify({'error': 'Unauthorized'}), 403

    patients = execute_query('SELECT id, name, email, mobile FROM users WHERE role = ?', ('patient',))
    return jsonify([dict(patient) for patient in patients]), 200

@app.route('/appointments', methods=['GET'])
def get_appointments():
    """Get appointments for logged-in user (patient or doctor)"""
    if not session.get('user_id'):
        return jsonify({'error': 'Not logged in'}), 401

    user_role = session.get('user_role')

    # If patient: show their appointments
    if user_role == 'patient':
        appointments = execute_query(
            '''SELECT a.id, a.patient_id, a.disease, a.appointment_date, a.status,
               u.name as patient_name FROM appointments a
               JOIN users u ON a.patient_id = u.id
               WHERE a.patient_id = ? ORDER BY a.appointment_date DESC''',
            (session['user_id'],)
        )
    # If doctor: show their appointments
    elif user_role == 'doctor':
        appointments = execute_query(
            '''SELECT a.id, a.patient_id, a.disease, a.appointment_date, a.status,
               u.name as patient_name FROM appointments a
               JOIN users u ON a.patient_id = u.id
               WHERE a.doctor_id = ? ORDER BY a.appointment_date DESC''',
            (session['user_id'],)
        )
    else:
        return jsonify({'error': 'Invalid user role'}), 400

    return jsonify([dict(apt) for apt in appointments]), 200

@app.route('/update_appointment', methods=['POST'])
def update_appointment():
    """Doctor updates appointment status"""
    if not session.get('user_id') or session.get('user_role') != 'doctor':
        return jsonify({'error': 'Unauthorized'}), 403

    data = request.get_json()
    if not all(k in data for k in ['appointment_id', 'status']):
        return jsonify({'error': 'Missing fields'}), 400

    if data['status'] not in ['pending', 'completed']:
        return jsonify({'error': 'Invalid status'}), 400

    try:
        execute_update(
            'UPDATE appointments SET status = ? WHERE id = ? AND doctor_id = ?',
            (data['status'], data['appointment_id'], session['user_id'])
        )
        return jsonify({'success': True, 'message': 'Appointment updated'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/create_bill', methods=['POST'])
def create_bill():
    """Doctor creates bill for patient"""
    if not session.get('user_id') or session.get('user_role') != 'doctor':
        return jsonify({'error': 'Unauthorized'}), 403

    data = request.get_json()
    if not all(k in data for k in ['patient_id', 'amount', 'description']):
        return jsonify({'error': 'Missing required fields'}), 400

    try:
        execute_update(
            'INSERT INTO bills (patient_id, doctor_id, amount, description) VALUES (?, ?, ?, ?)',
            (data['patient_id'], session['user_id'], data['amount'], data['description'])
        )
        return jsonify({'success': True, 'message': 'Bill created'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/create_report', methods=['POST'])
def create_report():
    """Doctor creates medical report for patient"""
    if not session.get('user_id') or session.get('user_role') != 'doctor':
        return jsonify({'error': 'Unauthorized'}), 403

    data = request.get_json()
    if not all(k in data for k in ['patient_id', 'title', 'description']):
        return jsonify({'error': 'Missing required fields'}), 400

    try:
        execute_update(
            'INSERT INTO reports (patient_id, doctor_id, title, description) VALUES (?, ?, ?, ?)',
            (data['patient_id'], session['user_id'], data['title'], data['description'])
        )
        return jsonify({'success': True, 'message': 'Report created'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== MISCELLANEOUS ====================

@app.route('/user', methods=['GET'])
def get_user():
    """Get current logged-in user info"""
    user = get_user_from_session()
    if not user:
        return jsonify({'error': 'Not logged in'}), 401
    return jsonify(user), 200

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'OK'}), 200

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
