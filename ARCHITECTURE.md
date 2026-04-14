# 🏥 Clinic Management System - Architecture & Flow Diagrams

## System Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                    USER'S BROWSER                             │
├──────────────────────────────────────────────────────────────┤
│  HTML (index.html, login.html, register.html, etc.)          │
│  CSS (style.css) + JavaScript (script.js + fetch API)        │
└─────────────────────────┬──────────────────────────────────────┘
                          │ HTTP Requests
                          │ JSON Messages
                          ▼
┌──────────────────────────────────────────────────────────────┐
│           FLASK WEB SERVER (Port 5000)                        │
├──────────────────────────────────────────────────────────────┤
│ app.py                                                       │
│  ├─ /register - Create new user                             │
│  ├─ /login - Authenticate user                              │
│  ├─ /book_appointment - Patient books appointment           │
│  ├─ /appointments - View appointments                       │
│  ├─ /patients - List all patients                           │
│  ├─ /create_report - Doctor creates report                 │
│  ├─ /create_bill - Doctor creates bill                     │
│  └─ More endpoints...                                       │
└─────────────────────────┬──────────────────────────────────────┘
                          │ SQL Queries
                          ▼
┌──────────────────────────────────────────────────────────────┐
│         SQLite DATABASE (clinic.db)                           │
├──────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐       │
│  │    USERS     │  │ APPOINTMENTS │  │   REPORTS    │       │
│  │              │  │              │  │              │       │
│  │ id           │  │ id           │  │ id           │       │
│  │ name         │  │ patient_id───┼──┼─patient_id   │       │
│  │ email        │  │ doctor_id────┼──┼─doctor_id    │       │
│  │ password     │  │ disease      │  │ title        │       │
│  │ role         │  │ date         │  │ description  │       │
│  │ mobile       │  │ status       │  │              │       │
│  └──────────────┘  └──────────────┘  └──────────────┘       │
│                                                               │
│  ┌──────────────┐                                            │
│  │    BILLS     │                                            │
│  │              │                                            │
│  │ id           │                                            │
│  │ patient_id   │                                            │
│  │ doctor_id    │                                            │
│  │ amount       │                                            │
│  │ description  │                                            │
│  └──────────────┘                                            │
└──────────────────────────────────────────────────────────────┘
```

---

## User Flow Diagrams

### Patient Flow

```
START
  │
  ▼
HOME PAGE (index.html)
  │
  ├─► REGISTER (register.html)
  │      │
  │      ▼
  │   POST /register
  │      │
  │      ▼
  │   User Created ✓
  │      │
  │      ▼
  │   Redirect to LOGIN
  │
  ▼
LOGIN (login.html)
  │
  ▼
POST /login
  │
  ▼
Session Created ✓
  │
  ▼
PATIENT DASHBOARD (patient_dashboard.html)
  │
  ├─► BOOK APPOINTMENT
  │      │
  │      ▼
  │   POST /book_appointment
  │      │
  │      ▼
  │   Appointment Created ✓
  │
  ├─► VIEW APPOINTMENTS
  │      │
  │      ▼
  │   GET /appointments
  │      │
  │      ▼
  │   Display Appointments
  │
  ├─► VIEW REPORTS
  │      │
  │      ▼
  │   GET /patient_reports
  │      │
  │      ▼
  │   Display Medical Reports
  │
  ├─► VIEW BILLS
  │      │
  │      ▼
  │   GET /patient_bills
  │      │
  │      ▼
  │   Display Bills
  │
  ▼
LOGOUT
  │
  ▼
POST /logout
  │
  ▼
Session Cleared ✓
  │
  ▼
REDIRECT TO HOME
```

### Doctor Flow

```
START
  │
  ▼
HOME PAGE (index.html)
  │
  ├─► REGISTER (register.html)
  │      │
  │      ├─► Select Role: "Doctor"
  │      │
  │      ▼
  │   POST /register
  │      │
  │      ▼
  │   Doctor Account Created ✓
  │      │
  │      ▼
  │   Redirect to LOGIN
  │
  ▼
LOGIN (login.html)
  │
  ▼
POST /login
  │
  ▼
Check Role = "Doctor" ✓
  │
  ▼
DOCTOR DASHBOARD (doctor_dashboard.html)
  │
  ├─► VIEW PATIENTS
  │      │
  │      ▼
  │   GET /patients
  │      │
  │      ▼
  │   Display All Patients
  │
  ├─► MANAGE APPOINTMENTS
  │      │
  │      ├─► GET /appointments
  │      │      │
  │      │      ▼
  │      │   Display Doctor's Appointments
  │      │
  │      └─► UPDATE APPOINTMENT STATUS
  │             │
  │             ▼
  │          POST /update_appointment
  │             │
  │             ▼
  │          Status Changed (pending→completed)
  │
  ├─► CREATE MEDICAL REPORT
  │      │
  │      ├─► Select Patient
  │      │
  │      ├─► Enter Title & Description
  │      │
  │      ▼
  │   POST /create_report
  │      │
  │      ▼
  │   Report Stored ✓
  │
  ├─► CREATE BILL
  │      │
  │      ├─► Select Patient
  │      │
  │      ├─► Enter Amount & Description
  │      │
  │      ▼
  │   POST /create_bill
  │      │
  │      ▼
  │   Bill Stored ✓
  │
  ▼
LOGOUT
  │
  ▼
POST /logout
  │
  ▼
Session Cleared ✓
  │
  ▼
REDIRECT TO HOME
```

---

## Data Flow Diagram

### Appointment Booking Flow

```
┌─────────────────────────────────────────────────────────┐
│ PATIENT BROWSER                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  patient_dashboard.html                                │
│  ├─ Form: disease, doctor_id, appointment_date        │
│  └─ Button: "Book Appointment"                         │
│        │                                               │
│        ▼                                               │
│  fetch('/book_appointment', {                          │
│      method: POST,                                     │
│      body: JSON                                        │
│  })                                                    │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ HTTP POST Request
                 │ {disease: "...", doctor_id: 1, ...}
                 ▼
┌─────────────────────────────────────────────────────────┐
│ FLASK BACKEND                                           │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ @app.route('/book_appointment', methods=['POST'])      │
│   ├─ Get JSON data                                    │
│   ├─ Validate inputs                                 │
│   ├─ Check user session                              │
│   └─ INSERT INTO appointments query                  │
│        │                                               │
│        ▼                                               │
│  execute_update(                                      │
│      'INSERT INTO appointments ...',                  │
│      (patient_id, doctor_id, disease, date, status) │
│  )                                                    │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ SQL Query (INSERT)
                 ▼
┌─────────────────────────────────────────────────────────┐
│ SQLite DATABASE                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ appointments table                                     │
│ ┌────┬────────────┬──────────┬────────┬──────┐        │
│ │ id │ patient_id │ doctor_id│ disease│ date │        │
│ ├────┼────────────┼──────────┼────────┼──────┤        │
│ │ 1  │ 1          │ 2        │Headache│ ...  │        │
│ │ 2  │ 1          │ 3        │Fever   │ ...  │        │
│ │ 3  │ 2          │ 1        │*NEW* ◄─┼──────┤        │
│ └────┴────────────┴──────────┴────────┴──────┘        │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ Query Result: SUCCESS
                 ▼
┌─────────────────────────────────────────────────────────┐
│ FLASK RESPONSE                                          │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ HTTP 201 Created                                       │
│ {                                                      │
│     "success": true,                                   │
│     "message": "Appointment booked"                    │
│ }                                                      │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ HTTP Response
                 ▼
┌─────────────────────────────────────────────────────────┐
│ PATIENT BROWSER                                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│ response.json()                                        │
│   │                                                    │
│   ▼                                                    │
│ if (response.ok) {                                     │
│     alert('Appointment booked successfully!');        │
│     loadPatientAppointments();  // Refresh list       │
│ }                                                      │
└─────────────────────────────────────────────────────────┘
```

---

## Authentication Flow

```
┌──────────────────┐
│ User Registers   │
└────────┬─────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ POST /register                       │
│ {name, email, password, role}        │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ Check: Email not in users table      │
│ Result: ✅ OK                        │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ INSERT into users table              │
│ Password: stored (plain text)        │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ Return: 201 Created                  │
│ Message: Registration successful     │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ User Logs In                         │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ POST /login                          │
│ {email, password}                    │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ SELECT user FROM users               │
│ WHERE email = ?                      │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ Check: Password matches              │
│ Result: ✅ OK                        │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ Create Session:                      │
│ session['user_id'] = user.id         │
│ session['user_role'] = user.role     │
│ session['user_name'] = user.name     │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ Store in LocalStorage:               │
│ localStorage['user'] = {             │
│     role: "patient/doctor",          │
│     name: "User Name"                │
│ }                                    │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ Return: 200 OK                       │
│ {role, name}                         │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────┐
│ Frontend: Check role                 │
│ If "patient" → Redirect patient_     │
│                 dashboard.html       │
│ If "doctor" → Redirect doctor_       │
│               dashboard.html         │
└──────────────────────────────────────┘
```

---

## API Call Sequence Diagram

```
Time
 │
 │  Frontend                    Backend                 Database
 │    │                           │                         │
 │    │  1. User clicks          │                         │
 │    │     "Book Appointment"   │                         │
 │    │                          │                         │
 │    │  2. Form filled          │                         │
 │    │     & submitted          │                         │
 │    │                          │                         │
 │    │  3. fetch() call         │                         │
 │    ├─────────────────────────>│                         │
 │    │  POST /book_appointment  │                         │
 │    │  {JSON data}             │                         │
 │    │                          │                         │
 │    │                          │  4. Validate data       │
 │    │                          │     Check session       │
 │    │                          │                         │
 │    │                          │  5. SQL INSERT query    │
 │    │                          ├────────────────────────>│
 │    │                          │  INSERT INTO            │
 │    │                          │  appointments (...)     │
 │    │                          │                         │
 │    │                          │  6. Insert record       │
 │    │                          │<────────────────────────┤
 │    │                          │  (Success / Error)      │
 │    │                          │                         │
 │    │  7. Response (201)       │                         │
 │    │<─────────────────────────┤                         │
 │    │  {success: true}         │                         │
 │    │                          │                         │
 │    │  8. Alert success        │                         │
 │    │     Refresh list         │                         │
 │    │     Display new data     │                         │
 │    │                          │                         │
 ▼
```

---

## Entity Relationship Diagram (ERD)

```
┌─────────────────┐
│     USERS       │
├─────────────────┤
│ id (PK)         │◄─────────┐
│ name            │          │
│ email (UNIQUE)  │          │
│ password        │          │
│ role            │          │ 1:N
│ mobile          │          │
│ created_at      │          │
└─────────────────┘          │
       │                      │
       │1                     │
     N:1                      │
       │                      │
       ▼                      │
┌──────────────────────┐      │
│  APPOINTMENTS        │      │
├──────────────────────┤      │
│ id (PK)              │      │
│ patient_id (FK)──────┼──────┤
│ doctor_id (FK)───────┼──────┘
│ disease              │
│ appointment_date     │
│ status               │
│ created_at           │
└──────────────────────┘

┌─────────────────┐
│    REPORTS      │
├─────────────────┤
│ id (PK)         │
│ patient_id (FK)─┼──► USERS
│ doctor_id (FK)──┼──► USERS
│ title           │
│ description     │
│ created_at      │
└─────────────────┘

┌─────────────────┐
│     BILLS       │
├─────────────────┤
│ id (PK)         │
│ patient_id (FK)─┼──► USERS
│ doctor_id (FK)──┼──► USERS
│ amount          │
│ description     │
│ created_at      │
└─────────────────┘
```

---

## Technology Stack Diagram

```
┌────────────────────────────────────────────────────┐
│              PRESENTATION LAYER                    │
├────────────────────────────────────────────────────┤
│  ┌────────────┐  ┌──────────────┐  ┌─────────────┐│
│  │    HTML    │  │     CSS      │  │ JavaScript  ││
│  │            │  │              │  │             ││
│  │ Forms      │  │ Styling      │  │ - Fetch API ││
│  │ Structure  │  │ Layout       │  │ - Events    ││
│  │ Templates  │  │ Responsive   │  │ - DOM       ││
│  └────────────┘  └──────────────┘  └─────────────┘│
└──────────────────────────────────────────────────┬─┘
                                                   │
                  HTTP/CORS (JSON)
                                                   │
┌──────────────────────────────────────────────────▼─┐
│              APPLICATION LAYER                     │
├────────────────────────────────────────────────────┤
│         ┌─────────────────────────────┐            │
│         │      FLASK WEB FRAMEWORK    │            │
│         └─────────────────────────────┘            │
│              │                                     │
│              ├─ Routing                           │
│              ├─ Request Handling                  │
│              ├─ Session Management                │
│              └─ Response Generation               │
└──────────────────────────────────────────────────┬─┘
                                                   │
                      SQL Queries
                                                   │
┌──────────────────────────────────────────────────▼─┐
│              DATA LAYER                            │
├────────────────────────────────────────────────────┤
│         ┌─────────────────────────────┐            │
│         │   SQLite Database (clinic) │            │
│         └─────────────────────────────┘            │
│           │           │         │       │          │
│           ▼           ▼         ▼       ▼          │
│         users  appointments  reports  bills       │
└────────────────────────────────────────────────────┘
```

---

**These diagrams should help you understand the complete architecture and flow of the application!**
