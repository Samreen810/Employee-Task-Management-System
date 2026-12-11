# Employee Task Management System

A menu-driven Core Python project for employee records, task assignment,
progress tracking and employee-wise reports.

## Requirements
- Python 3.9 or later
- No third-party packages

## Run
Open a terminal in the project folder and execute:

```bash
python main.py
```

## Demo credentials
- Admin username: `admin`
- Admin password: `admin123`
- Employee username: employee ID (example `E101`)
- Employee password: employee ID (example `E101`)

Register an employee first from the Admin menu. The employee login is a
simple demonstration login, not production authentication.

## Storage
Employee and task data are stored in JSON files under `storage/`.
The files are created automatically if missing.

## Notes
- Tasks use ISO dates: YYYY-MM-DD.
- Employee IDs and task IDs are generated automatically.
- This is a learning/demo application. For production, add password hashing,
  role-based authorization, backups, stronger validation and audit controls.
