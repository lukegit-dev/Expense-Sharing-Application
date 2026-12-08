
from flask import request
from datetime import date
from decimal import Decimal, InvalidOperation

from backend.database.database import get_session, create_expense


def form(res_type, params):

    if request.method != "POST":
        return {
            "status": "error",
            "message": "Expense submission requires POST"
        }, 405

    params = params or {}

    # Check user authentication
    session_id = params.get("session_id")

    record = get_session(session_id) if session_id else None

    if not record:
        return {
            "status": "error",
            "message": "Authentication required"
        }, 401

    user_id = record["user_id"]

    # Retrieve submitted information
    title = params.get("title")
    amount = params.get("amount")
    category = params.get("category")
    expense_date = params.get("expense_date")
    description = params.get("description", "")

    # Check required fields
    if not all([title, amount, category, expense_date]):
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

    if len(title.strip()) > 100:
        return {
            "status": "error",
            "message": "Expense title is too long"
        }, 400

    # Validate amount
    try:
        amount = Decimal(amount)

        if not amount.is_finite() or amount <= 0:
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

    # Validate date
    try:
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

    # Save expense to database
    expense_id = create_expense(
        user_create_id=user_id,
        classification=category,
        title=title.strip(),
        amount=amount,
        expense_date=expense_date.isoformat(),
        description=description.strip()
    )

    return {
        "status": "success",
        "message": "Expense submitted successfully",
        "expense_id": expense_id
    }, 201
