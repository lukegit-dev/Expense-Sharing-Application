
import sqlite3
import shutil
from pathlib import Path


DATABASE_PATH = Path(__file__).resolve().parent / "main.db"
BACKUP_PATH = DATABASE_PATH.with_name("main.db.before_approval.bak")


def migrate():
    if not DATABASE_PATH.exists():
        raise FileNotFoundError(
            f"Database not found: {DATABASE_PATH}"
        )

    # Create a backup before changing the database.
    if not BACKUP_PATH.exists():
        shutil.copy2(DATABASE_PATH, BACKUP_PATH)
        print(f"Database backup created: {BACKUP_PATH}")

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        cursor.execute("PRAGMA table_info(Expenses)")
        columns = {
            column[1]
            for column in cursor.fetchall()
        }

        if not columns:
            raise RuntimeError("Expenses table was not found.")

        migrations = {
            "Status": """
                ALTER TABLE Expenses
                ADD COLUMN Status TEXT NOT NULL
                DEFAULT 'Pending'
                CHECK (Status IN ('Pending', 'Approved', 'Rejected'))
            """,
            "Approved_By": """
                ALTER TABLE Expenses
                ADD COLUMN Approved_By INTEGER
                REFERENCES Users(ID)
            """,
            "Approval_Date": """
                ALTER TABLE Expenses
                ADD COLUMN Approval_Date TEXT
            """,
            "Approval_Comment": """
                ALTER TABLE Expenses
                ADD COLUMN Approval_Comment TEXT
            """
        }

        for column, sql in migrations.items():
            if column not in columns:
                cursor.execute(sql)
                print(f"Added column: {column}")
            else:
                print(f"Already exists: {column}")

        connection.commit()

        cursor.execute("PRAGMA table_info(Expenses)")
        print("\nUpdated Expenses columns:")

        for column in cursor.fetchall():
            print(column[1])

        print("\nMigration completed successfully.")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    migrate()



from datetime import datetime, timezone

from backend.database.database import (
    get_connection,
    get_session,
    extend_session
)


def expense_approval(res_type, params):
    """Approve or reject an expense."""

    if res_type not in ("approve", "reject"):
        return {
            "status": "error",
            "message": "Invalid expense approval action."
        }

    session_id = params.get("session_id")

    if not session_id:
        return {
            "status": "error",
            "message": "You must be logged in."
        }

    session = get_session(session_id)

    if not session:
        return {
            "status": "error",
            "message": "Your session has expired. Please log in again."
        }

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT ID, Type, Department_ID, User_Status
            FROM Users
            WHERE ID = ?
            """,
            (session["user_id"],)
        )

        manager = cursor.fetchone()

        if not manager or manager["User_Status"] != "enabled":
            return {
                "status": "error",
                "message": "Your account is not authorised."
            }

        if manager["Type"] not in ("admin", "team_leader"):
            return {
                "status": "error",
                "message": "You do not have permission to approve expenses."
            }

        expense_id = params.get("expense_id")

        try:
            expense_id = int(expense_id)
        except (TypeError, ValueError):
            return {
                "status": "error",
                "message": "A valid expense ID is required."
            }

        comment = (params.get("comment") or "").strip()

        if len(comment) > 500:
            return {
                "status": "error",
                "message": "The approval comment cannot exceed 500 characters."
            }

        cursor.execute(
            """
            SELECT
                Expenses.ID,
                Expenses.Status,
                Users.Department_ID
            FROM Expenses
            JOIN Users
                ON Expenses.user_create_ID = Users.ID
            WHERE Expenses.ID = ?
            """,
            (expense_id,)
        )

        expense = cursor.fetchone()

        if not expense:
            return {
                "status": "error",
                "message": "Expense not found."
            }

        # Team leaders can only decide on expenses
        # submitted by users in their own department.
        if manager["Type"] == "team_leader":
            if (
                manager["Department_ID"] is None
                or expense["Department_ID"] != manager["Department_ID"]
            ):
                return {
                    "status": "error",
                    "message": "You cannot manage expenses outside your department."
                }

        if expense["Status"] != "Pending":
            return {
                "status": "error",
                "message": "This expense has already been processed."
            }

        new_status = (
            "Approved" if res_type == "approve" else "Rejected"
        )

        approval_date = datetime.now(timezone.utc).isoformat(
            timespec="seconds"
        )

        cursor.execute(
            """
            UPDATE Expenses
            SET
                Status = ?,
                Approved_By = ?,
                Approval_Date = ?,
                Approval_Comment = ?
            WHERE ID = ?
              AND Status = 'Pending'
            """,
            (
                new_status,
                manager["ID"],
                approval_date,
                comment,
                expense_id
            )
        )

        if cursor.rowcount != 1:
            connection.rollback()

            return {
                "status": "error",
                "message": "The expense could not be updated. Please refresh and try again."
            }

        connection.commit()

        extend_session(session_id)

        return {
            "status": "success",
            "message": f"Expense {new_status.lower()} successfully.",
            "expense_id": expense_id,
            "new_status": new_status
        }

    except Exception:
        connection.rollback()

        return {
            "status": "error",
            "message": "An error occurred while processing the expense."
        }

    finally:
        connection.close()
