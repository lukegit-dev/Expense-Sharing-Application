
import sqlite3
from backend.database.database import get_connection


def list_budgets():
    conn = get_connection()

    try:
        rows = conn.execute(
            """
            SELECT
                Budgets.*,
                COALESCE(SUM(
                    CASE
                        WHEN Expenses.Status = 'Approved'
                        THEN Expenses.Amount
                        ELSE 0
                    END
                ), 0) AS Spent_Amount,
                Budgets.Amount - COALESCE(SUM(
                    CASE
                        WHEN Expenses.Status = 'Approved'
                        THEN Expenses.Amount
                        ELSE 0
                    END
                ), 0) AS Remaining_Amount
            FROM Budgets
            LEFT JOIN Expenses
                ON Budgets.ID = Expenses.Budget_Assigned_ID
            GROUP BY Budgets.ID
            ORDER BY Budgets.Year DESC, Budgets.Name
            """
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


def find_budget(budget_id):
    conn = get_connection()

    try:
        row = conn.execute(
            "SELECT * FROM Budgets WHERE ID = ?",
            (budget_id,)
        ).fetchone()

        return dict(row) if row else None

    finally:
        conn.close()


def validate_details(data):
    if not data.get("name", "").strip():
        raise ValueError("Budget name is required")

    if int(data["year"]) < 2000:
        raise ValueError("Invalid financial year")

    amount = float(data["amount"])

    if not 0 < amount < float("inf"):
        raise ValueError("Budget amount must be a positive finite number")

    if data.get("status", "open") not in ("open", "closed"):
        raise ValueError("Invalid budget status")


def add_budget(data):
    validate_details(data)

    conn = get_connection()

    try:
        cursor = conn.execute(
            """
            INSERT INTO Budgets (
                Name, Description, Department_ID,
                Year, Amount, Classification, Status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["name"].strip(),
                data.get("description"),
                data.get("department_id") or None,
                int(data["year"]),
                float(data["amount"]),
                data.get("classification") or None,
                data.get("status", "open")
            )
        )

        conn.commit()

        return cursor.lastrowid

    finally:
        conn.close()


def update_budget(budget_id, data):
    validate_details(data)

    conn = get_connection()

    try:
        spent = conn.execute(
            """
            SELECT COALESCE(SUM(Amount), 0)
            FROM Expenses
            WHERE Budget_Assigned_ID = ?
              AND Status = 'Approved'
            """,
            (budget_id,)
        ).fetchone()[0]

        if float(data["amount"]) < spent:
            raise ValueError(
                f"Budget amount cannot be less than the £{spent:.2f} already spent."
            )

        cursor = conn.execute(
            """
            UPDATE Budgets
            SET Name = ?, Description = ?,
                Department_ID = ?, Year = ?,
                Amount = ?, Classification = ?,
                Status = ?
            WHERE ID = ?
            """,
            (
                data["name"].strip(),
                data.get("description"),
                data.get("department_id") or None,
                int(data["year"]),
                float(data["amount"]),
                data.get("classification") or None,
                data.get("status", "open"),
                budget_id
            )
        )

        conn.commit()

        return cursor.rowcount > 0

    finally:
        conn.close()


def remove_budget(budget_id):
    conn = get_connection()

    try:
        conn.execute("BEGIN IMMEDIATE")

        expenses = conn.execute(
            """
            SELECT COUNT(*) FROM Expenses
            WHERE Budget_Assigned_ID = ?
            """,
            (budget_id,)
        ).fetchone()[0]

        if expenses > 0:
            raise ValueError(
                "Budget contains expenses. Close it instead."
            )

        cursor = conn.execute(
            "DELETE FROM Budgets WHERE ID = ?",
            (budget_id,)
        )

        conn.commit()

        return cursor.rowcount > 0

    except sqlite3.IntegrityError as error:
        raise ValueError(
            "Budget is linked to existing records"
        ) from error

    finally:
        conn.close()
