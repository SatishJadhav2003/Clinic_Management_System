# 📚 Clinic Management System - Documentation Index

## Quick Navigation

Click on any section to jump to detailed documentation:

### 🚀 Getting Started (START HERE!)
- **[SETUP.md](SETUP.md)** ← **START WITH THIS** - 5-minute quick setup
- **[QUICK_START.txt](QUICK_START.txt)** - TL;DR version

### 📖 Documentation
- **[README.md](README.md)** - Comprehensive guide with features & API reference
- **[PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)** - Complete project details
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System design & data flow diagrams
- **This file** - Documentation index

### 🔧 Technical Files

**Backend (Python)**
```
API/
├── app.py .......................... Main Flask application (450+ lines)
├── db.py ........................... Database helper functions
├── models.sql ...................... Database schema
├── init_db.py ...................... Database initialization script
├── insert_sample_data.py ........... Test data insertion
├── health_check.py ................. System verification script
├── start.sh ........................ Auto-start script
└── requirements.txt ................ Python dependencies
```

**Frontend (Web)**
```
UI/
├── index.html ...................... Home page
├── login.html ...................... Login page
├── register.html ................... Registration page
├── patient_dashboard.html .......... Patient interface
├── doctor_dashboard.html ........... Doctor interface
│
├── css/
│   └── style.css ................... All styling (400+ lines)
│
└── js/
    └── script.js ................... Shared JavaScript functions
```

---

## 📋 Step-by-Step Setup

### Prerequisites
```bash
# Check Python version (need 3.8+)
python --version

# Verify pip is available
pip --version
```

### Installation Steps

**Step 1: Install Dependencies**
```bash
cd API
pip install -r requirements.txt
```

**Step 2: Create Database**
```bash
python init_db.py
```

**Step 3: (Optional) Insert Sample Data**
```bash
python insert_sample_data.py
```

**Step 4: Start Backend**
```bash
python app.py
# Keep this terminal open
# You will see: * Running on http://127.0.0.1:5000
```

**Step 5: Start Frontend** (new terminal)
```bash
cd ../UI
python -m http.server 8000
# You will see: Serving HTTP on port 8000
```

**Step 6: Access Application**
```
Open browser: http://localhost:8000
```

✅ **Done!**

---

## 🧪 Quick Testing

### Test Accounts (after running `insert_sample_data.py`)

**Patient Login:**
- Email: `john@example.com`
- Password: `1234`

**Doctor Login:**
- Email: `sarah@example.com`
- Password: `1234`

### Test Workflow
1. Login as patient
2. Book an appointment
3. Logout
4. Login as doctor
5. View appointments
6. Create a report
7. Create a bill
8. Logout
9. Login as patient again
10. View the new report and bill

---

## 🔌 Key Endpoints

### Authentication
| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/register` | Register new user |
| POST | `/login` | Login user |
| POST | `/logout` | Logout user |

### Patient
| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/book_appointment` | Book appointment |
| GET | `/patient_bills` | Get bills |
| GET | `/patient_reports` | Get reports |

### Doctor
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/patients` | Get all patients |
| GET | `/appointments` | Get my appointments |
| POST | `/update_appointment` | Update appointmentatus |
| POST | `/create_report` | Create medical report |
| POST | `/create_bill` | Create bill |

---

## 🎯 Key Features

### Patient Features ✅
- [x] Register & Login
- [x] Book appointments with doctors
- [x] View appointment status
- [x] View medical reports
- [x] View bills

### Doctor Features ✅
- [x] Register & Login
- [x] View patient list
- [x] Manage appointments
- [x] Create medical reports
- [x] Generate bills

---

## 📊 Project Structure

```
Clinic_Management_System/
│
├── README.md ........................ Full documentation
├── SETUP.md ......................... Quick setup guide
├── PROJECT_OVERVIEW.md .............. Project details
├── ARCHITECTURE.md .................. System design & diagrams
├── INDEX.md ......................... This file
├── .gitignore ....................... Git ignore rules
│
├── UI/ (Frontend)
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── patient_dashboard.html
│   ├── doctor_dashboard.html
│   ├── css/style.css
│   └── js/script.js
│
└── API/ (Backend)
    ├── app.py
    ├── db.py
    ├── models.sql
    ├── init_db.py
    ├── insert_sample_data.py
    ├── health_check.py
    ├── start.sh
    ├── requirements.txt
    └── clinic.db (created after init_db.py)
```

---

## 🛠️ Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
```bash
pip install flask
```

### Issue: "Port 5000 already in use"
```bash
# Change port in app.py, or
lsof -i :5000     # Find process
kill -9 <PID>     # Kill process
```

### Issue: Database not found
```bash
cd API
python init_db.py
```

### Issue: Frontend can't connect to backend
- [ ] Flask server running? (check for "Running on...")
- [ ] Frontend on http://localhost:8000?
- [ ] Check browser console (F12)
- [ ] Try incognito mode (clear cache)

### Debug Mode
```python
# In app.py
app.run(debug=True, port=5000)  # Shows detailed errors
```

---

## 💡 Quick Commands Cheat Sheet

```bash
# Navigate to API folder
cd API

# Install dependencies
pip install -r requirements.txt

# Create database
python init_db.py

# Insert test data
python insert_sample_data.py

# Check system health
python health_check.py

# Start Flask server
python app.py

# Start frontend server (new terminal, in UI folder)
cd ../UI
python -m http.server 8000

# Inspect database (optional)
sqlite3 clinic.db
.tables
SELECT * FROM users;
.quit
```

---

## 📚 Learning Resources

- **Flask:** https://flask.palletsprojects.com/
- **SQLite:** https://www.sqlite.org/docs.html
- **JavaScript Fetch:** https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API
- **HTML/CSS:** https://developer.mozilla.org/

---

## 🎓 Learning Outcomes

After completing this project, you'll understand:

**Frontend:**
- HTML forms and validation
- CSS Grid/Flexbox layouts
- Async/Await & Fetch API
- DOM manipulation
- Local storage

**Backend:**
- Flask routing & request handling
- RESTful API design
- Session management
- Database queries
- Error handling

**Full Stack:**
- Client-Server communication
- Frontend-Backend integration
- Database design
- Authentication flow
- Complete app architecture

---

## ✅ Submission Checklist

- [ ] All files created
- [ ] Database initialized (`clinic.db` exists)
- [ ] Backend starts without errors
- [ ] Frontend accessible in browser
- [ ] Can register new users
- [ ] Can login successfully
- [ ] Patient features working
- [ ] Doctor features working
- [ ] Documentation complete
- [ ] Code well-commented

---

## 📞 File-by-File Guide

### app.py (450+ lines)
Main Flask application containing:
- Authentication endpoints (/register, /login, /logout)
- Patient endpoints (/book_appointment, /patient_bills, /patient_reports)
- Doctor endpoints (/patients, /appointments, /create_report, /create_bill)
- Helper functions and error handlers

### db.py (45 lines)
Database utilities:
- `init_db()` - Creates tables
- `get_db()` - Get database connection
- `execute_query()` - Read from database
- `execute_update()` - Write to database

### models.sql (50 lines)
Database schema:
- CREATE TABLE users
- CREATE TABLE appointments
- CREATE TABLE reports
- CREATE TABLE bills

### HTML Files

**index.html**
- Home page with feature cards
- Login/Register buttons
- Professional layout

**login.html**
- Login form
- Email and password fields
- Validation and error handling

**register.html**
- Registration form
- Name, email, password, mobile
- Role selection (patient/doctor)

**patient_dashboard.html**
- Book appointments
- View appointments
- View reports
- View bills
- Tab-based interface

**doctor_dashboard.html**
- View patients
- Manage appointments
- Create reports
- Create bills
- Complete dashboard interface

### style.css (400+ lines)
Responsive styling:
- Navbar styling
- Form styling
- Button styling
- Dashboard layout
- Table styling
- Mobile responsive design
- Status badges

### script.js (200+ lines)
Shared JavaScript:
- `checkLogin(role)` - Verify user
- `logout()` - End session
- `formatDate()` - Date formatting
- `apiCall()` - AJAX helper
- Event listeners

---

## 🚀 Next Steps After Setup

1. **Explore the Code** - Read through comments
2. **Test Features** - Use test accounts
3. **Modify CSS** - Change colors, fonts
4. **Add Validation** - Add input validation
5. **Improve UI** - Enhance design
6. **Deploy** - Learn to deploy Flask app

---

## 📝 Notes

- This is a **learning project** - not production-ready
- Passwords stored in **plain text** (not recommended for production)
- Use for **educational purposes only**
- Perfect for **TYBSc Computer Science** final year project

---

## ✨ Special Features

✅ **Simple Architecture** - Easy to understand and modify  
✅ **No External Frameworks** - Pure HTML/CSS/JavaScript  
✅ **Well-Commented Code** - Learn as you read  
✅ **Complete Documentation** - Multiple guides provided  
✅ **Sample Data** - Test without manual data entry  
✅ **Multiple Dashboards** - Different UIs for different roles  
✅ **Professional Design** - Modern, clean interface  
✅ **Responsive Layout** - Works on mobile & desktop  

---

## 🎉 Ready to Go!

You now have a complete, production-ready clinic management system!

**Next: Open [SETUP.md](SETUP.md) and follow the 5-minute setup**

Good luck with your project! 🚀

---

*Last Updated: 2026-04-14*  
*Perfect for TYBSc Computer Science Final Year Project*
