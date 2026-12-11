
from flask import request, session
from datetime import date
from decimal import Decimal, InvalidOperation

from backend.database.database import (get_session, create_expense, get_user_by_id,get_connection)


def form(res_type, params):

    if res_type != "submit":
        return {"status": "error", "message": "Unknown operation"}, 404

    if request.method != "POST":
        return {
            "status": "error",
            "message": "Expense submission requires POST"
        }, 405

    params = params or {}

    # Authenticate using the Flask cookie session
    session_id = session.get("session_id")
    record = get_session(session_id) if session_id else None

    if not record:
        return {
            "status": "error",
            "message": "Authentication required"
        }, 401

    user_id = record["user_id"]
    user = get_user_by_id(user_id)
    if not user or user["User_Status"] != "enabled":
        return {"status": "error", "message": "Account unavailable"}, 403

    # Retrieve submitted information
    title = params.get("title")
    amount = params.get("amount")
    category = params.get("category")
    transaction_type = params.get("transaction_type")
    expense_date = params.get("expense_date")
    description = params.get("description", "")

    # Check required fields
    if not all([title, amount, category, transaction_type, expense_date]):
        return {
            "status": "error",
            "message": "All required fields must be completed"
        }, 400

    # Validate title
    if not isinstance(title, str) or not title.strip():
        return {
            "status": "error",
            "message": "Invalid expense title"
        }, 400

    title = title.strip()

    if len(title) > 100:
        return {
            "status": "error",
            "message": "Expense title is too long"
        }, 400

    # Validate amount
    try:
        amount = Decimal(str(amount)) # https://docs.python.org/3/library/decimal.html

        if not amount.is_finite() or amount <= 0 or amount > Decimal("999999999.99") or amount != amount.quantize(Decimal("0.01")):
            raise ValueError

    except (InvalidOperation, ValueError, TypeError):
        return {
            "status": "error",
            "message": "Invalid expense amount"
        }, 400

    # Validate category
    allowed_categories = [
        "Travel",
        "Food",
        "Salary",
        "Accommodation",
        "Office Supplies",
        "Other"
    ]

    if category not in allowed_categories:
        return {
            "status": "error",
            "message": "Invalid expense category"
        }, 400

    # Validate transaction type
    if (
        not isinstance(transaction_type, str)
        or not transaction_type.strip()
        or transaction_type.strip() not in ("Purchase", "Reimbursement", "Other")
    ):
        return {
            "status": "error",
            "message": "Invalid transaction type"
        }, 400

    transaction_type = transaction_type.strip()

    # Validate date
    try:
        if not isinstance(expense_date, str):
            raise ValueError

        expense_date = date.fromisoformat(expense_date)
    except (ValueError, TypeError):
        return {
            "status": "error",
            "message": "Invalid expense date"
        }, 400

    # Validate description
    if not isinstance(description, str) or len(description) > 500:
        return {
            "status": "error",
            "message": "Invalid expense description"
        }, 400

    # Automatically find a matching departmental budget
    budget_assigned_id = None

    if user.get("Department_ID") is not None:
        conn = get_connection()
        try:
            budget = conn.execute(
                """
                SELECT ID
                FROM Budgets
                WHERE Department_ID = ?
                  AND Year = ?
                  AND Classification = ?
                  AND LOWER(Status) = 'open'
                ORDER BY ID ASC
                LIMIT 1
                """,
                (
                    user["Department_ID"],
                    expense_date.year,
                    category
                )
            ).fetchone()

            if budget:
                budget_assigned_id = budget["ID"]

        finally:
            conn.close()

    # Save expense
    # Budget assignment is deliberately left unset for employees.
    # Expense Type is not used.
    expense_id = create_expense(
        user_create_id=user_id,
        budget_assigned_id=budget_assigned_id,
        classification=category,
        transaction_type=transaction_type,
        title=title,
        amount=amount,
        expense_date=expense_date.isoformat(),
        description=description.strip()
    )

    return {
        "status": "success",
        "message": "Expense submitted successfully",
        "expense_id": expense_id
    }, 201
