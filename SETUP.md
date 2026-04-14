# 🚀 Clinic Management System - Quick Start Guide

## ⚡ 5-Minute Setup

### Windows, Mac, or Linux

#### Step 1: Install Python Dependencies

```bash
# Navigate to API folder
cd API

# Install required libraries
pip install -r requirements.txt
```

#### Step 2: Initialize Database

```bash
# Still in API folder
python init_db.py
```

You should see:
```
✅ Database initialized successfully!
```

#### Step 3: Start Backend Server

```bash
# Still in API folder
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

**Keep this terminal open!**

#### Step 4: Open Frontend in Browser

**Option A: Direct File Open**
```
File → Open File
Navigate to: Clinic_Management_System/UI/index.html
```

**Option B: Use Python HTTP Server (Recommended)**

Open a NEW terminal:
```bash
# Navigate to UI folder
cd UI

# Start server
python -m http.server 8000
```

Then open browser and go to:
```
http://localhost:8000
```

---

## 🧪 Test the Application

### Create Test Accounts

**Test Patient:**
- Name: John Patient
- Email: patient@example.com
- Password: 1234
- Mobile: 9876543210
- Role: Patient

**Test Doctor:**
- Name: Dr. Sarah Smith
- Email: doctor@example.com
- Password: 1234
- Mobile: 9123456789
- Role: Doctor

### Test Workflow

1. **Register** as Patient (use details above)
2. **Register** as Doctor (use details above)
3. **Login** as Patient
4. **Book Appointment** with doctor=1
5. **Logout** and **Login** as Doctor
6. **View Appointments** - See patient's appointment
7. **Create Report** for that patient
8. **Create Bill** for that patient
9. **Logout** and **Login** as Patient
10. **View Reports** and **Bills**

---

## 🔗 Port Configuration

If ports are busy, change them:

**Flask Backend** - Change in `API/app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Changed from 5000
```

Also update in all `.html` files:
```javascript
fetch('http://localhost:5001/...')  // Changed from 5000
```

**Frontend Server** - Change in terminal:
```bash
python -m http.server 9000  # Changed from 8000
```

---

## 📊 Database Location

After running `init_db.py`, you'll have:

```
API/
├── clinic.db              ← Your database file
├── app.py
├── db.py
├── models.sql
├── init_db.py
└── requirements.txt
```

To inspect database (optional):

```bash
# Install sqlite3 (if not already installed)
pip install sqlite3

# Open database
sqlite3 clinic.db

# View tables
.tables

# View users
SELECT * FROM users;

# Exit
.quit
```

---

## ❌ Common Issues & Fixes

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Fix:**
```bash
pip install flask
```

### Issue: "Address already in use" Error

**Fix:**
```bash
# Find process using port 5000
lsof -i :5000        # macOS/Linux
netstat -ano | findstr :5000  # Windows

# Kill the process
kill -9 <PID>         # macOS/Linux
taskkill /PID <PID> /F  # Windows

# Or use different port (see Port Configuration above)
```

### Issue: CORS Error in Console

**Fix:** Add to `app.py` after `app = Flask(__name__)`:
```python
from flask_cors import CORS
CORS(app)
```

Then install:
```bash
pip install flask-cors
```

### Issue: "clinic.db not found"

**Fix:**
```bash
# Navigate to API folder
cd API

# Run initialization
python init_db.py
```

### Issue: Frontend can't connect to backend

**Checklist:**
- [ ] Flask server is running (check terminal for "Running on...")
- [ ] Flask is on `http://localhost:5000`
- [ ] Both frontend and backend are on your localhost
- [ ] Check browser console (F12) for exact error
- [ ] Try in Incognito mode (clear cache)

---

## 📁 Project Layout

```
Clinic_Management_System/
│
├── README.md
├── SETUP.md (this file)
│
├── UI/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── patient_dashboard.html
│   ├── doctor_dashboard.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
└── API/
    ├── app.py           (Main Flask app)
    ├── db.py            (Database functions)
    ├── models.sql       (Database schema)
    ├── init_db.py       (Setup script - RUN THIS FIRST)
    ├── requirements.txt (Python dependencies)
    └── clinic.db        (Created after running init_db.py)
```

---

## ✅ Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Flask installed (`pip install flask`)
- [ ] `init_db.py` has been run
- [ ] `clinic.db` file exists in API folder
- [ ] Flask server running on `http://localhost:5000`
- [ ] Frontend accessible at `http://localhost:8000` (or opened as file)
- [ ] Can register new user
- [ ] Can login successfully
- [ ] Can see appropriate dashboard (patient/doctor)

---

## 🆘 Getting Help

1. **Check Flask Terminal** for backend errors
2. **Check Browser Console** (F12) for frontend errors
3. **Verify Database** - Make sure `clinic.db` exists
4. **Restart Both Servers** - Kill and restart Flask and HTTP server
5. **Clear Browser Cache** - Try incognito/private window

---

## 📚 Next Steps

Once everything is working:

1. **Explore the Code** - Read through `app.py` and understand Flask routing
2. **Modify Features** - Add new fields to forms
3. **Improve UI** - Enhance CSS styling
4. **Add Validation** - Add more input validation
5. **Deploy** - Learn to deploy Flask app to cloud

---

**Good luck with your project! 🎉**

For questions, check `README.md` for detailed documentation.
