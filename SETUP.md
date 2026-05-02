# Setup Guide — Credit Risk & Loan Monitoring Platform

## Prerequisites

Before you start, make sure you have the following installed:

| Requirement | Version | Download |
|-------------|---------|----------|
| Python | 3.10 or higher | https://www.python.org/downloads/ |
| XAMPP | Any recent version | https://www.apachefriends.org/ |
| Git (optional) | Any | https://git-scm.com/ |

---

## Step 1 — Install XAMPP and Start MySQL

1. Download and install XAMPP from https://www.apachefriends.org/
2. Open the **XAMPP Control Panel**
3. Click **Start** next to **MySQL**
4. Once it shows green and says **Running**, MySQL is ready

> **Important:** This project connects to MySQL on **port 3307**, not the default 3306.
> If your XAMPP MySQL is on port 3306, you must either:
> - Change the port in XAMPP → Config → `my.ini` → set `port=3307`
> - **Or** update `app/python/db.py` line 6 → change `"port": 3307` to `"port": 3306`

---

## Step 2 — Create the Database

1. Open your browser and go to **http://localhost/phpmyadmin**
2. Click **New** in the left sidebar
3. Enter database name: `loan_manager`
4. Set collation to `utf8mb4_general_ci`
5. Click **Create**

Now import the schema:

1. Click on `loan_manager` in the left sidebar
2. Click the **Import** tab at the top
3. Click **Choose File** and select `schema.sql` from the project root
4. Scroll down and click **Go**

You should see a success message. The following tables will be created:
- `User`, `Admin`, `Staff`, `Borrower`
- `Branch`, `Loan`, `Payment`, `EMI_Schedule`
- `Payment_Allocation`, `Loan_Risk_Status`, `Risk_Bucket`, `Audit_Log`

---

## Step 3 — Install Python Dependencies

Open a terminal (PowerShell or Command Prompt) and navigate to the project:

```
cd path\to\DBMS_project-Credit-risk-and-Loan-monitoring-Platform-\app
```

Install all required packages:

```
pip install -r requirements.txt
```

This installs:
- **fastapi** — web framework
- **uvicorn** — server to run the app
- **mysql-connector-python** — MySQL database driver
- **bcrypt** — password hashing
- **jinja2** — HTML template rendering
- **python-multipart** — form data parsing

---

## Step 4 — Seed the Database (Demo Users)

This step creates sample users so you can log in and test immediately.

Navigate to the python folder:

```
cd path\to\DBMS_project-Credit-risk-and-Loan-monitoring-Platform-\app\python
```

Run the seed script:

```
python seed.py
```

You should see output like:

```
Branches: Downtown Branch (id=1), Uptown Branch (id=2)
Admin:    admin1 / password123
Staff:    staff_downtown / password123  (branch: Downtown)
Staff:    staff_uptown / password123  (branch: Uptown)
Borrower: borrower1 / password123  (branch: Downtown)
Borrower: borrower2 / password123  (branch: Uptown)

Done. All users created with password: password123
```

> **Note:** Only run `seed.py` once. Running it again will create duplicate users.

---

## Step 5 — Start the Application

Make sure you are in the `app/python` directory:

```
cd path\to\DBMS_project-Credit-risk-and-Loan-monitoring-Platform-\app\python
```

Start the server:

```
python -m uvicorn main:app --reload
```

You should see:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [...] using WatchFiles
INFO:     Application startup complete.
```

Open your browser and go to: **http://127.0.0.1:8000**

---

## Step 6 — Log In

Use the demo accounts created by the seed script. All passwords are `password123`.

| Role | Username | Password | Access |
|------|----------|----------|--------|
| Admin | `admin1` | `password123` | Manage branches, users, view all audit logs |
| Staff | `staff_downtown` | `password123` | Approve/reject loans, Downtown Branch |
| Staff | `staff_uptown` | `password123` | Approve/reject loans, Uptown Branch |
| Borrower | `borrower1` | `password123` | Request loans, make payments, Downtown Branch |
| Borrower | `borrower2` | `password123` | Request loans, make payments, Uptown Branch |

---

## Project Structure

```
DBMS_project-Credit-risk-and-Loan-monitoring-Platform-/
├── schema.sql                  ← Database schema (run once in phpMyAdmin)
├── SETUP.md                    ← This file
├── README.md
├── features.md
├── normalization.md
└── app/
    ├── requirements.txt        ← Python dependencies
    ├── python/                 ← Backend (Python / FastAPI)
    │   ├── main.py             ← App entry point, routes setup
    │   ├── db.py               ← Database connection and query helper
    │   ├── auth.py             ← Authentication, sessions, password hashing
    │   ├── audit.py            ← Audit log helper
    │   ├── seed.py             ← Demo data seeder (run once)
    │   └── routers/
    │       ├── admin.py        ← Admin endpoints
    │       ├── staff.py        ← Staff endpoints
    │       └── borrower.py     ← Borrower endpoints
    └── frontend/               ← Frontend (HTML / CSS / JS)
        ├── static/
        │   ├── app.js          ← All frontend logic
        │   └── style.css       ← Styles
        └── templates/
            ├── login.html
            ├── admin/index.html
            ├── staff/index.html
            └── borrower/index.html
```

---

## Common Issues

### "uvicorn is not recognized"
Run with `python -m uvicorn` instead of just `uvicorn`:
```
python -m uvicorn main:app --reload
```

### "Can't connect to MySQL" / database error on startup
- Make sure XAMPP MySQL is running (green in the Control Panel)
- Check that the port in `app/python/db.py` matches your XAMPP MySQL port (3306 or 3307)
- Make sure the `loan_manager` database was created and schema was imported

### "Table doesn't exist" error
- You forgot to import `schema.sql` — go back to Step 2

### "Duplicate entry" when running seed.py
- You already ran `seed.py` before — the users already exist, no action needed

### Port 8000 already in use
Start the server on a different port:
```
python -m uvicorn main:app --reload --port 8001
```
Then open http://127.0.0.1:8001

---

## Stopping the Server

Press `Ctrl + C` in the terminal where the server is running.
