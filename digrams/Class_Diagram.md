# Class Diagram

```mermaid
classDiagram
    class User {
        +int id
        +string name
        +string email
        +string password
        +string role
        +string mobile
        +datetime created_at
        +register()
        +login()
        +logout()
    }

    class Patient {
        +bookAppointment()
        +viewAppointments()
        +viewReports()
        +viewBills()
    }

    class Doctor {
        +viewPatients()
        +viewAppointments()
        +updateAppointmentStatus()
        +createReport()
        +createBill()
    }

    class Appointment {
        +int id
        +int patient_id
        +int doctor_id
        +string disease
        +datetime appointment_date
        +string status
        +datetime created_at
    }

    class Report {
        +int id
        +int patient_id
        +int doctor_id
        +string title
        +string description
        +datetime created_at
    }

    class Bill {
        +int id
        +int patient_id
        +int doctor_id
        +float amount
        +string description
        +datetime created_at
    }

    class ClinicSystemAPI {
        +register()
        +login()
        +book_appointment()
        +get_appointments()
        +update_appointment()
        +create_report()
        +create_bill()
        +patient_reports()
        +patient_bills()
        +get_patients()
    }

    User <|-- Patient
    User <|-- Doctor
    Patient "1" --> "many" Appointment : books
    Doctor "1" --> "many" Appointment : manages
    Patient "1" --> "many" Report : receives
    Doctor "1" --> "many" Report : creates
    Patient "1" --> "many" Bill : receives
    Doctor "1" --> "many" Bill : creates
    ClinicSystemAPI ..> User : uses
    ClinicSystemAPI ..> Appointment : manages
    ClinicSystemAPI ..> Report : manages
    ClinicSystemAPI ..> Bill : manages
```
