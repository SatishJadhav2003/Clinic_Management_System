# ER Diagram

```mermaid
erDiagram
    USERS {
        int id PK
        string name
        string email UK
        string password
        string role
        string mobile
        datetime created_at
    }

    APPOINTMENTS {
        int id PK
        int patient_id FK
        int doctor_id FK
        string disease
        datetime appointment_date
        string status
        datetime created_at
    }

    REPORTS {
        int id PK
        int patient_id FK
        int doctor_id FK
        string title
        string description
        datetime created_at
    }

    BILLS {
        int id PK
        int patient_id FK
        int doctor_id FK
        float amount
        string description
        datetime created_at
    }

    USERS ||--o{ APPOINTMENTS : books_as_patient
    USERS ||--o{ APPOINTMENTS : handles_as_doctor
    USERS ||--o{ REPORTS : receives_as_patient
    USERS ||--o{ REPORTS : creates_as_doctor
    USERS ||--o{ BILLS : receives_as_patient
    USERS ||--o{ BILLS : creates_as_doctor
```
