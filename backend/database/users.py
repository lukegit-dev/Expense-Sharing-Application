
from backend.database.database import get_connection
from werkzeug.security import generate_password_hash
import sqlite3


USER_COLUMNS = """
    ID, Name, Username, Email, Address,
    Department_ID, Title, Title_M, Type, User_Status
"""

VALID_ROLES = {"standard", "admin"}
VALID_STATUSES = {"enabled", "disabled"}


def list_users():
    """Return all registered users without password hashes."""
    conn = get_connection()

    try:
        rows = conn.execute(
            f"SELECT {USER_COLUMNS} FROM Users ORDER BY Name"
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


def find_user(user_id):
    """Return a single user using their unique ID."""
    conn = get_connection()

    try:
        row = conn.execute(
            f"SELECT {USER_COLUMNS} FROM Users WHERE ID = ?",
            (user_id,)
        ).fetchone()

        return dict(row) if row else None

    finally:
        conn.close()


def validate_details(data):
    """Validate user account information."""

    for field in ("name", "username", "email"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f"{field.capitalize()} is required")

    if "@" in data["username"]:
        raise ValueError("Username cannot contain an @ symbol")

    if "@" not in data["email"]:
        raise ValueError("A valid email address is required")

    if data.get("type", "standard") not in VALID_ROLES:
        raise ValueError("Invalid user role")

    if data.get("user_status", "enabled") not in VALID_STATUSES:
        raise ValueError("Invalid account status")


def add_user(data):
    """Create a new user account with a hashed password."""

    validate_details(data)

    password = data.get("password", "")

    if not isinstance(password, str) or len(password) < 8:
        raise ValueError("Password must contain at least 8 characters")

    conn = get_connection()

    try:
        cursor = conn.execute(
            """
            INSERT INTO Users (
                Name, Username, Email, Address,
                password_hash, Department_ID,
                Title, Title_M, Type, User_Status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["name"].strip(),
                data["username"].strip(),
                data["email"].strip(),
                data.get("address"),
                generate_password_hash(password),
                data.get("department_id") or None,
                data.get("title"),
                data.get("title_m"),
                data.get("type", "standard"),
                data.get("user_status", "enabled")
            )
        )

        conn.commit()

        return cursor.lastrowid

    except sqlite3.IntegrityError as error:
        raise ValueError(
            "Username or email already exists, or department is invalid"
        ) from error

    finally:
        conn.close()
