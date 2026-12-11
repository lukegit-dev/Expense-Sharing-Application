
from flask import session

from backend.login import login as _login
from backend.logout import logout as _logout
from backend.user_admin import user_admin as _user_admin
from backend.form import form as _form

from backend.database.database import get_session
from backend.database.expenses import list_expenses

from backend.budget_admin import budget_admin as _budget
from backend.expense_approval import expense_approval


def expenses_handler(res_type, params):
    """Retrieve expenses for authorised management users."""

    if res_type != "list":
        return {
            "status": "error",
            "message": "Invalid expense request"
        }, 404

    session_id = params.get("session_id")
    record = get_session(session_id) if session_id else None

    if not record:
        return {
            "status": "error",
            "message": "Authentication required"
        }, 401

    try:
        expenses = list_expenses(record["user_id"])

        return {
            "status": "success",
            "expenses": expenses
        }, 200

    except PermissionError as error:
        return {
            "status": "error",
            "message": str(error)
        }, 403


def _expense(res_type, params):
    # Resolve the expense handler only when requested.
    from backend import expenses
    handler = getattr(expenses, "expense", None)
    if handler is None:
        return {"message": "Expense handler is not implemented"}, 501
    return handler(res_type, params)


def handle(resource, res_type, params):
    params = dict(params or {})

    handlers = {
        "login": _login,
        "logout": _logout,
        "users": _user_admin,
        "form": _form,
        "expenses": expenses_handler,
        "budgets": _budget,
        "expense_approval": expense_approval
    }

    handler = handlers.get(resource)

    if handler is None:
        return {
            "message": f"Resource '{resource}' not found"
        }, 404

    # Only the server-side dispatcher supplies the authentication ID.
    params.pop("session_ID", None)
    params["session_id"] = session.get("session_id")

    return handler(res_type, params)
