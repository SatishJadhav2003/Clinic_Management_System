# Use Case Diagram

```mermaid
flowchart LR
    Patient([Patient])
    Doctor([Doctor])

    UC1((Register))
    UC2((Login))
    UC3((Book Appointment))
    UC4((View Appointments))
    UC5((View Reports))
    UC6((View Bills))
    UC7((View Patients))
    UC8((Update Appointment Status))
    UC9((Create Report))
    UC10((Create Bill))
    UC11((Logout))

    Patient --- UC1
    Patient --- UC2
    Patient --- UC3
    Patient --- UC4
    Patient --- UC5
    Patient --- UC6
    Patient --- UC11

    Doctor --- UC1
    Doctor --- UC2
    Doctor --- UC4
    Doctor --- UC7
    Doctor --- UC8
    Doctor --- UC9
    Doctor --- UC10
    Doctor --- UC11
```
