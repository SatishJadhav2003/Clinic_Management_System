# Activity Diagram

```mermaid
flowchart TD
    A([Start]) --> B[Open Login Page]
    B --> C{Credentials Valid?}
    C -- No --> D[Show Error]
    D --> B

    C -- Yes --> E{Role?}

    E -- Patient --> F[Open Patient Dashboard]
    F --> G[Book Appointment / View Reports / View Bills]
    G --> H([Logout])

    E -- Doctor --> I[Open Doctor Dashboard]
    I --> J[View Appointments]
    J --> K[Update Appointment Status]
    K --> L[Create Report / Create Bill]
    L --> H

    H --> M([End])
```
