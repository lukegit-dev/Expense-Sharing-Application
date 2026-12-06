
from backend.database.database import get_connection


USER_COLUMNS = """
    ID, Name, Username, Email, Address,
    Department_ID, Title, Title_M, Type, User_Status
"""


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
