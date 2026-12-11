
import sqlite3
from werkzeug.security import generate_password_hash
from backend.database.database import get_connection


USER_COLUMNS = """
    ID, Name, Username, Email, Address,
    Department_ID, Title, Title_M, Type, User_Status
"""

VALID_ROLES = {"standard", "team_leader", "admin"}
VALID_STATUSES = {"enabled", "disabled"}


def management_actor(conn, actor_id):
    actor = conn.execute(
        "SELECT ID, Type, User_Status, Department_ID FROM Users WHERE ID = ?",
        (actor_id,)
    ).fetchone()

    if not actor or actor["User_Status"] != "enabled":
        raise PermissionError("Account unavailable")

    if actor["Type"] == "admin":
        return actor

    if actor["Type"] == "team_leader" and actor["Department_ID"] is not None:
        return actor

    raise PermissionError("User management access required")


def check_department(actor, target):
    if actor["Type"] == "admin":
        return

    if target["Department_ID"] != actor["Department_ID"]:
        raise PermissionError("User is outside your department")


def list_expenses(actor_id=None):
    """Return expenses visible to the current actor."""

    conn = get_connection()

    try:
        actor = conn.execute(
            "SELECT ID, Type, User_Status, Department_ID FROM Users WHERE ID = ?",
            (actor_id,)
        ).fetchone()
        if not actor or actor["User_Status"] != "enabled":
            raise PermissionError("Account unavailable")
        if actor["Type"] == "standard":
            rows = conn.execute(
                "SELECT * FROM Expenses WHERE user_create_ID = ? ORDER BY Expense_Date DESC, ID DESC",
                (actor_id,)
            ).fetchall()
            return [dict(row) for row in rows]
        if actor["Type"] not in ("admin", "team_leader"):
            raise PermissionError("Expense access required")
        if actor["Type"] == "team_leader" and actor["Department_ID"] is None:
            raise PermissionError("No department assigned")

        if actor and actor["Type"] == "team_leader":
            rows = conn.execute(
                """
                SELECT Expenses.*
                FROM Expenses
                JOIN Users ON Expenses.user_create_ID = Users.ID
                WHERE Users.Department_ID = ?
                ORDER BY Expenses.Expense_Date DESC, Expenses.ID DESC
                """,
                (actor["Department_ID"],)
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT *
                FROM Expenses
                ORDER BY Expense_Date DESC, ID DESC
                """
            ).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


def find_expense(user_id, actor_id=None):
    """Find an expense by its unique ID."""

    conn = get_connection()

    try:
        actor = management_actor(conn, actor_id) if actor_id is not None else None

        row = conn.execute(
            "SELECT * FROM Expenses WHERE ID = ?",
            (user_id,)
        ).fetchone()

        if row and actor:
            if actor["Type"] == "team_leader":
                expense_user = conn.execute(
                    "SELECT Department_ID FROM Users WHERE ID = ?",
                    (row["user_create_ID"],)
                ).fetchone()

                if not expense_user or expense_user["Department_ID"] != actor["Department_ID"]:
                    raise PermissionError("Expense is outside your department")

        return dict(row) if row else None

    finally:
        conn.close()


def validate_details(data):
    """Validate user information."""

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


def add_user(data, actor_id=None):
    """Create a new user account."""

    validate_details(data)

    password = data.get("password", "")

    if not isinstance(password, str) or len(password) < 8:
        raise ValueError("Password must contain at least 8 characters")

    conn = get_connection()

    try:
        conn.execute("BEGIN IMMEDIATE")

        if actor_id is not None:
            actor = management_actor(conn, actor_id)

            if actor["Type"] == "team_leader":
                if data.get("type", "standard") != "standard":
                    raise PermissionError("Team leaders can only create standard accounts")

                if str(data.get("department_id")) != str(actor["Department_ID"]):
                    raise PermissionError("You can only create users in your own department")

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

        actor = management_actor(conn, actor_id) if actor_id is not None else None

        existing = conn.execute(
            "SELECT Type, User_Status, Department_ID FROM Users WHERE ID = ?",
            (user_id,)
        ).fetchone()

        if not existing:
            return False

        if actor and actor["Type"] == "team_leader":
            check_department(actor, existing)

            if existing["Type"] != "standard" or role != "standard":
                raise PermissionError("Team leaders can only edit standard accounts")

            if str(data.get("department_id")) != str(actor["Department_ID"]):
                raise PermissionError("Team leaders cannot transfer users between departments")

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

        if actor_id is not None:
            actor = management_actor(conn, actor_id)

            if actor["Type"] != "admin":
                raise PermissionError("Only administrators can delete accounts")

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