
import sqlite3
from werkzeug.security import generate_password_hash
from backend.database.database import get_connection


USER_COLUMNS = """
    ID, Name, Username, Email, Address,
    Department_ID, Title, Title_M, Type, User_Status
"""

VALID_ROLES = {"standard", "team_leader", "admin"}
VALID_STATUSES = {"enabled", "disabled"}


def list_users():
    """Return all users without password hashes."""

    conn = get_connection()

    try:
        rows = conn.execute(
            f"SELECT {USER_COLUMNS} FROM Users ORDER BY Name"
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


def find_user(user_id):
    """Find a user by their unique ID."""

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
        raise ValueError("Invalid username")

    if "@" not in data["email"]:
        raise ValueError("Invalid email address")

    if data.get("type", "standard") not in VALID_ROLES:
        raise ValueError("Invalid user role")

    if data.get("user_status", "enabled") not in VALID_STATUSES:
        raise ValueError("Invalid account status")


def add_user(data):
    """Create a new user account."""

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
            "Duplicate username/email or invalid department"
        ) from error

    finally:
        conn.close()


def update_user(user_id, data, actor_id=None):
    """Update an existing user account."""

    validate_details(data)

    role = data.get("type", "standard")
    status = data.get("user_status", "enabled")
    password = data.get("password", "")

    if password and (
        not isinstance(password, str) or len(password) < 8
    ):
        raise ValueError(
            "Password must contain at least 8 characters"
        )

    if actor_id == user_id and (
        role != "admin" or status != "enabled"
    ):
        raise ValueError(
            "You cannot disable or demote your own account"
        )

    conn = get_connection()

    try:
        conn.execute("BEGIN IMMEDIATE")

        existing = conn.execute(
            "SELECT Type, User_Status FROM Users WHERE ID = ?",
            (user_id,)
        ).fetchone()

        if not existing:
            return False

        if (
            existing["Type"] == "admin"
            and existing["User_Status"] == "enabled"
            and (role != "admin" or status != "enabled")
        ):
            count = conn.execute(
                """
                SELECT COUNT(*) FROM Users
                WHERE Type = 'admin'
                AND User_Status = 'enabled'
                """
            ).fetchone()[0]

            if count <= 1:
                raise ValueError(
                    "At least one enabled administrator is required"
                )

        conn.execute(
            """
            UPDATE Users
            SET Name = ?, Username = ?, Email = ?,
                Address = ?, Department_ID = ?,
                Title = ?, Title_M = ?, Type = ?,
                User_Status = ?
            WHERE ID = ?
            """,
            (
                data["name"].strip(),
                data["username"].strip(),
                data["email"].strip(),
                data.get("address"),
                data.get("department_id") or None,
                data.get("title"),
                data.get("title_m"),
                role,
                status,
                user_id
            )
        )

        if password:
            conn.execute(
                "UPDATE Users SET password_hash = ? WHERE ID = ?",
                (generate_password_hash(password), user_id)
            )

        if (
            password
            or role != existing["Type"]
            or status != existing["User_Status"]
        ):
            conn.execute(
                "DELETE FROM authentication WHERE user_id = ?",
                (user_id,)
            )

        conn.commit()
        return True

    except sqlite3.IntegrityError as error:
        raise ValueError(
            "Duplicate username/email or invalid department"
        ) from error

    finally:
        conn.close()


def remove_user(user_id, actor_id=None):
    """Delete an existing user safely."""

    if user_id == actor_id:
        raise ValueError("You cannot delete your own account")

    conn = get_connection()

    try:
        conn.execute("BEGIN IMMEDIATE")

        user = conn.execute(
            "SELECT Type, User_Status FROM Users WHERE ID = ?",
            (user_id,)
        ).fetchone()

        if not user:
            return False

        if (
            user["Type"] == "admin"
            and user["User_Status"] == "enabled"
        ):
            count = conn.execute(
                """
                SELECT COUNT(*) FROM Users
                WHERE Type = 'admin'
                AND User_Status = 'enabled'
                """
            ).fetchone()[0]

            if count <= 1:
                raise ValueError(
                    "Cannot delete the last enabled administrator"
                )

        conn.execute(
            "DELETE FROM authentication WHERE user_id = ?",
            (user_id,)
        )

        conn.execute(
            "DELETE FROM Users WHERE ID = ?",
            (user_id,)
        )

        conn.commit()
        return True

    except sqlite3.IntegrityError as error:
        conn.rollback()

        raise ValueError(
            "Account is linked to existing records. "
            "Disable it instead."
        ) from error

    finally:
        conn.close()
