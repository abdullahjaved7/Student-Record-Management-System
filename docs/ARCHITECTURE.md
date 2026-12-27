# Architecture

## Overview

The original console application remains in the repository root. The web application is a separate FastAPI service and a React client. Both use the same student validation rules from `student.py`.

```text
Browser (React)
    -> FastAPI routers
        -> services
            -> Student validation
            -> SQLAlchemy
                -> PostgreSQL
```

PostgreSQL is the application database. Docker Compose starts it, and a local PostgreSQL server can be used with the same connection string. SQLite remains available when PostgreSQL is not installed.

## Business rules preserved

- A grade of 40 or higher is a pass, unless an administrator changes the pass mark.
- Age and grade must be between 0 and 100 inclusive.
- A name must contain a non-space character.
- New student IDs are one above the highest existing ID. Deleted IDs are not reused.
- Name search is an exact, case-insensitive match. A separate contains filter handles partial names.
- When two students share the highest or lowest grade, the lowest student ID is shown as the single top or bottom student. Every tied student is also listed.

## Database

```mermaid
erDiagram
    USERS {
        int id PK
        string email UK
        string full_name
        string password_hash
        string role
        bool is_active
    }
    STUDENTS {
        int id PK
        string name
        int age
        numeric grade
    }
    SETTINGS {
        string key PK
        string value
    }
    AUDIT_LOG {
        int id PK
        string actor_email
        string action
        string entity
        string entity_id
    }
```

`students.id` is assigned by the application so imported JSON identifiers can be preserved. The JSON import inserts missing IDs and skips IDs that already exist. It does not update or delete existing rows.

## Roles

| Action | Administrator | Teacher |
| --- | --- | --- |
| View records, analytics, and reports | Yes | Yes |
| Register, edit, and import students | Yes | Yes |
| Delete a student | Yes | No |
| Change the pass mark | Yes | No |
| Manage users | Yes | No |

## API

Interactive documentation is served at `/docs` when the API is running.

| Method | Path | Purpose |
| --- | --- | --- |
| POST | `/api/auth/login` | Sign in |
| POST | `/api/auth/logout` | Sign out |
| GET | `/api/auth/me` | Current user |
| GET | `/api/students` | Search, filter, sort, and paginate |
| POST | `/api/students` | Register a student |
| PUT | `/api/students/{id}` | Update a student |
| DELETE | `/api/students/{id}` | Delete a student |
| POST | `/api/students/import` | Import CSV |
| GET | `/api/students/export` | Export the current filter as CSV |
| GET | `/api/analytics` | Dashboard statistics |
| GET | `/api/reports/students.pdf` | Student report |
| GET | `/api/reports/analytics.pdf` | Statistics report |
| GET | `/api/users` | List accounts |
| PUT | `/api/settings` | Change the pass mark |
