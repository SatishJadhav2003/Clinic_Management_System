# Sequence Diagram

## Patient Books Appointment

```mermaid
sequenceDiagram
    actor Patient
    participant UI as Frontend UI
    participant API as Flask API
    participant DB as SQLite DB

    Patient->>UI: Fill appointment form
    UI->>API: POST /book_appointment
    API->>API: Validate session and input
    API->>DB: INSERT INTO appointments
    DB-->>API: Insert success
    API-->>UI: 201 Appointment booked
    UI-->>Patient: Show success message
```

## Doctor Creates Report

```mermaid
sequenceDiagram
    actor Doctor
    participant UI as Frontend UI
    participant API as Flask API
    participant DB as SQLite DB

    Doctor->>UI: Submit report form
    UI->>API: POST /create_report
    API->>API: Verify doctor session
    API->>DB: INSERT INTO reports
    DB-->>API: Insert success
    API-->>UI: 201 Report created
    UI-->>Doctor: Show confirmation
```
