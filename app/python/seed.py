"""
Run from the app/ directory:  python seed.py
Inserts two branches, one admin, two staff (one per branch),
and two borrowers (one per branch).
Passwords are all:  123
"""
from db import query
from auth import hash_password, new_id

PW = "123"


def insert_user(username, role):
    uid = new_id()
    query(
        "INSERT INTO User (user_id, username, password_hash, role) VALUES (%s, %s, %s, %s)",
        (uid, username, hash_password(PW), role),
        fetch=False
    )
    return uid


# ── Branches ──────────────────────────────────────────────────────────────────
query("INSERT INTO Branch (branch_name, location) VALUES (%s, %s)", ("Badda Branch", "Dhaka"), fetch=False)
query("INSERT INTO Branch (branch_name, location) VALUES (%s, %s)", ("Mirpur Branch",   "Dhaka"),  fetch=False)

branches = query("SELECT branch_id, branch_name FROM Branch ORDER BY branch_id")
b1, b2 = branches[0]["branch_id"], branches[1]["branch_id"]
print(f"Branches: {branches[0]['branch_name']} (id={b1}), {branches[1]['branch_name']} (id={b2})")

# ── Admin ─────────────────────────────────────────────────────────────────────
uid = insert_user("admin1", "admin")
aid = new_id()
query("INSERT INTO Admin (admin_id, user_id, name) VALUES (%s, %s, %s)", (aid, uid, "Admin"), fetch=False)
print(f"Admin:    admin1 / {PW}")

# ── Staff ─────────────────────────────────────────────────────────────────────
uid = insert_user("staff_badda", "staff")
sid = new_id()
query("INSERT INTO Staff (staff_id, user_id, name, branch_id) VALUES (%s, %s, %s, %s)", (sid, uid, "Mahbubul Haque", b1), fetch=False)
print(f"Staff:    staff_badda / {PW}  (branch: Badda)")

uid = insert_user("staff_mirpur", "staff")
sid = new_id()
query("INSERT INTO Staff (staff_id, user_id, name, branch_id) VALUES (%s, %s, %s, %s)", (sid, uid, "Md Rahman", b2), fetch=False)
print(f"Staff:    staff_mirpur / {PW}  (branch: Mirpur)")

# ── Borrowers ─────────────────────────────────────────────────────────────────
uid = insert_user("borrower1", "borrower")
query(
    "INSERT INTO Borrower (user_id, name, phone, address, email, dob, pan_no, branch_id) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)",
    (uid, "Mahbub", "01716370474", "Khulna,Bangladesh", "mahbub@gmail.com", "2006-11-06", "ABCDE1234F", b1),
    fetch=False
)
print(f"Borrower: borrower1 / {PW}  (branch: Badda)")

uid = insert_user("borrower2", "borrower")
query(
    "INSERT INTO Borrower (user_id, name, phone, address, email, dob, pan_no, branch_id) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)",
    (uid, "Rahim Uddin", "01711234567", "Dhaka,Bangladesh", "[EMAIL_ADDRESS]", "1990-11-07", "BGD1234567", b2),
    fetch=False
)
print(f"Borrower: borrower2 / {PW}  (branch: Mirpur)")

# ── Risk Bucket seed (safe to re-run, will error if already exists — ignore) ──
for row in [(1,"Current"),(2,"30+ Days"),(3,"60+ Days"),(4,"90+ Days")]:
    try:
        query("INSERT INTO Risk_Bucket (bucket_id, bucket_name) VALUES (%s, %s)", row, fetch=False)
    except Exception:
        pass

print("\nDone. All users created with password:", PW)
