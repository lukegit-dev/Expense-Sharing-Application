
import os
import sqlite3
import uuid
from datetime import datetime, timedelta

DB_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "main.db")
)


def get_connection():
    conn = sqlite3.connect(DB_PATH) # https://docs.python.org/3/library/sqlite3.html
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_connection()
    try:
        # Initialise the database tables: Departments, Users, Budgets, Expenses and Authentication.
        # Checks if the schemas already exist before adding them.
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS Departments (
                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                Name TEXT NOT NULL,
                Supervisor_ID INTEGER,
                FOREIGN KEY (Supervisor_ID) REFERENCES Users (ID)
            );

            CREATE TABLE IF NOT EXISTS Users (
                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                Name TEXT NOT NULL,
                Username TEXT UNIQUE,
                Email TEXT UNIQUE,
                Address TEXT,
                password_hash TEXT,
                Department_ID INTEGER,
                Title TEXT,
                Title_M TEXT,
                Type TEXT DEFAULT 'standard',
                User_Status TEXT DEFAULT 'enabled',
                FOREIGN KEY (Department_ID) REFERENCES Departments (ID)
            );

            CREATE TABLE IF NOT EXISTS Budgets (
                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                Name TEXT NOT NULL,
                Description TEXT,
                Department_ID INTEGER,
                Year INTEGER NOT NULL,
                Amount REAL NOT NULL,
                Classification TEXT,
                Status TEXT DEFAULT 'open',
                FOREIGN KEY (Department_ID) REFERENCES Departments (ID)
            );

            CREATE TABLE IF NOT EXISTS Expenses (
                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                user_create_ID INTEGER,
                Budget_Assigned_ID INTEGER,
                Classification TEXT,
                Transaction_Type TEXT,
                Title TEXT,
                Amount NUMERIC,
                Expense_Date TEXT,
                Description TEXT,
                Status TEXT NOT NULL DEFAULT 'Pending'
                    CHECK (Status IN ('Pending', 'Approved', 'Rejected')),
                Approved_By INTEGER,
                Approval_Date TEXT,
                Approval_Comment TEXT,
                FOREIGN KEY (user_create_ID) REFERENCES Users (ID),
                FOREIGN KEY (Approved_By) REFERENCES Users (ID),
                FOREIGN KEY (Budget_Assigned_ID) REFERENCES Budgets (ID)
            );

            CREATE TABLE IF NOT EXISTS authentication (
                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT UNIQUE,
                user_id INTEGER,
                expires_at TEXT,
                created_at TEXT,
                last_activity TEXT
            );
            """
        )

        # Remove legacy authentication columns without resetting the database.
        conn.execute("BEGIN IMMEDIATE")
        auth_columns = {
            row["name"] for row in conn.execute("PRAGMA table_info(authentication)")
        }
        duplicate_columns = {
            "session": "session_id",
            "sessions": "session_id",
            "user": "user_id",
            "users": "user_id",
            "timelimit": "expires_at",
            "timelimits": "expires_at",
            "time_limit": "expires_at",
            "expiry": "expires_at"
        }
        for old_column, current_column in duplicate_columns.items():
            if old_column in auth_columns:
                # Preserve a legacy value if the current field is empty.
                conn.execute(
                    f'UPDATE authentication SET "{current_column}" = "{old_column}" '
                    f'WHERE "{current_column}" IS NULL AND "{old_column}" IS NOT NULL'
                )
                conn.execute(f'ALTER TABLE authentication DROP COLUMN "{old_column}"')

        # Add any missing columns to existing Expenses tables
        expense_columns = [
            row["name"]
            for row in conn.execute(
                "PRAGMA table_info(Expenses)"
            ).fetchall()
        ]

        if "Title" not in expense_columns:
            conn.execute("ALTER TABLE Expenses ADD COLUMN Title TEXT")

        if "Amount" not in expense_columns:
            conn.execute("ALTER TABLE Expenses ADD COLUMN Amount NUMERIC")

        if "Expense_Date" not in expense_columns:
            conn.execute("ALTER TABLE Expenses ADD COLUMN Expense_Date TEXT")

        if "Description" not in expense_columns:
            conn.execute("ALTER TABLE Expenses ADD COLUMN Description TEXT")

        # Remove the old Expense Type column
        expense_columns = [
            row["name"]
            for row in conn.execute(
                "PRAGMA table_info(Expenses)"
            ).fetchall()
        ]

        if "Type" in expense_columns:
            conn.execute("ALTER TABLE Expenses DROP COLUMN Type")

        conn.execute("INSERT OR IGNORE INTO Departments (ID, Name) VALUES (1, 'Engineering')")

        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


# ---------- User helpers ----------

def get_user_by_id(user_id):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM Users WHERE ID = ?", (user_id,)
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_user_by_name(name):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM Users WHERE Username = ?", (name,)
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_user_by_email(email):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM Users WHERE Email = ?", (email,)
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def create_user(name, email=None, password_plaintext=None, address=None,
                department_id=None, title=None, title_m=None,
                user_type="standard", user_status="enabled", username=None):
    from werkzeug.security import generate_password_hash
    conn = get_connection()
    try:
        cur = conn.execute(
            """INSERT OR IGNORE INTO Users
               (Name, Username, Email, Address, password_hash, Department_ID, Title, Title_M, Type, User_Status)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (name, username or name, email, address, generate_password_hash(password_plaintext), department_id, title, title_m, user_type, user_status),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def set_user_status(user_id, status):
    conn = get_connection()
    try:
        conn.execute("UPDATE Users SET User_Status = ? WHERE ID = ?", (status, user_id))
        conn.commit()
    finally:
        conn.close()


# ---------- Department helpers ----------

def get_department(department_id):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM Departments WHERE ID = ?", (department_id,)
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def create_department(name, supervisor_id=None):
    conn = get_connection()
    try:
        cur = conn.execute(
            "INSERT INTO Departments (Name, Supervisor_ID) VALUES (?, ?)",
            (name, supervisor_id),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


# ---------- Budget helpers ----------

def create_budget(department, year, amount, name=None,
                  description=None, classification=None, status="open"):
    conn = get_connection()
    try:
        cur = conn.execute(
            """
            INSERT INTO Budgets
                (Name, Description, Department_ID, Year, Amount,
                 Classification, Status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                name or f"Department {department} Budget",
                description,
                department,
                year,
                amount,
                classification,
                status
            ),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def get_budget(budget_id):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM Budgets WHERE ID = ?", (budget_id,)
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


# ---------- Expense helpers ----------

def create_expense(user_create_id, budget_assigned_id=None,
                   classification=None, transaction_type=None,
                   title=None, amount=None, expense_date=None,
                   description=None):

    conn = get_connection()
    try:
        cur = conn.execute(
            """INSERT INTO Expenses
               (user_create_ID, Budget_Assigned_ID, Classification,
                Transaction_Type, Title, Amount,
                Expense_Date, Description)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                user_create_id,
                budget_assigned_id,
                classification,
                transaction_type,
                title,
                str(amount) if amount is not None else None,
                expense_date,
                description
            ),
        )

        conn.commit()
        return cur.lastrowid

    finally:
        conn.close()


def get_expenses_by_user(user_id):
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT * FROM Expenses WHERE user_create_ID = ?", (user_id,)
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


# ---------- Authentication helpers ----------

SESSION_MINUTES = 15


def _now():
    return datetime.utcnow()


def _expires():
    return (_now() + timedelta(minutes=SESSION_MINUTES)).isoformat()


def get_user_by_identifier(identifier):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM Users WHERE Username = ? OR Email = ?",
            (identifier, identifier),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def validate_user(identifier, password):
    from werkzeug.security import check_password_hash
    
    user = get_user_by_identifier(identifier)

    if not user:
        return None
    
    stored = user.get("password_hash")
    
    if stored is None or not check_password_hash(stored, password or ""): # https://werkzeug.palletsprojects.com/en/stable/utils/#werkzeug.security.check_password_hash
        return None

    if (user.get("User_Status") or "enabled").lower() != "enabled":
        return None
    
    return user


def create_session(user_id):
    session_id = str(uuid.uuid4()) # https://docs.python.org/3/library/uuid.html
    now = _now().isoformat()
    expires = _expires()
    conn = get_connection()
    try:
        conn.execute(
            """INSERT INTO authentication
               (session_id, user_id, expires_at, created_at, last_activity)
               VALUES (?, ?, ?, ?, ?)""",
            (session_id, user_id, expires, now, now),
        )
        conn.commit()
    finally:
        conn.close()
    return session_id


def get_session(session_id):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM authentication WHERE session_id = ?",
            (session_id,),
        ).fetchone()
        if not row:
            return None
        data = dict(row)
        expires = data.get("expires_at")
        if expires:
            try:
                if datetime.fromisoformat(expires) < _now():
                    return None
            except ValueError:
                pass
        return data
    finally:
        conn.close()


def extend_session(session_id, minutes=SESSION_MINUTES):
    session = get_session(session_id)
    if not session:
        return False
    new_expiry = (_now() + timedelta(minutes=minutes)).isoformat()
    conn = get_connection()
    try:
        conn.execute(
            """UPDATE authentication
               SET expires_at = ?, last_activity = ?
               WHERE session_id = ?""",
            (new_expiry, _now().isoformat(), session_id),
        )
        conn.commit()
        return True
    finally:
        conn.close()


def delete_session(session_id):
    conn = get_connection()
    try:
        conn.execute("DELETE FROM authentication WHERE session_id = ?", (session_id,))
        conn.commit()
    finally:
        conn.close()


init_db()

create_user(
    name="Test Admin",
    username="admin",
    email="admin@example.com",
    password_plaintext="password123",
    address="123 Test Street",
    department_id=1,
    title="Manager",
    title_m="Mr",
    user_type="admin",
    user_status="enabled",
)
