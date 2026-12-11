
from datetime import datetime, timezone
from decimal import Decimal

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
        connection.execute("BEGIN IMMEDIATE")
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
                Expenses.Budget_Assigned_ID,
                Expenses.Amount,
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

        # Team leaders can only manage expenses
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

        # Check the remaining budget before approving.
        if (
            res_type == "approve"
            and expense["Budget_Assigned_ID"] is not None
        ):
            cursor.execute(
                """
                SELECT Amount
                FROM Budgets
                WHERE ID = ?
                """,
                (expense["Budget_Assigned_ID"],)
            )

            budget = cursor.fetchone()

            if not budget:
                return {
                    "status": "error",
                    "message": "The assigned budget could not be found."
                }

            cursor.execute(
                """
                SELECT COALESCE(SUM(Amount), 0) AS Total_Approved
                FROM Expenses
                WHERE Budget_Assigned_ID = ?
                  AND Status = 'Approved'
                """,
                (expense["Budget_Assigned_ID"],)
            )

            approved_total = Decimal(
                str(cursor.fetchone()["Total_Approved"])
            )

            budget_amount = Decimal(str(budget["Amount"]))
            expense_amount = Decimal(str(expense["Amount"]))

            remaining_budget = budget_amount - approved_total

            if expense_amount > remaining_budget:
                return {
                    "status": "error",
                    "message": (
                        f"Insufficient budget. Only "
                        f"{remaining_budget:.2f} remains."
                    )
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
