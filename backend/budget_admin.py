from flask import request

from backend.database.database import (
    get_session,
    extend_session,
    get_connection
)

from backend.database.users import find_user

from backend.database.budgets import (
    list_budgets,
    find_budget,
    add_budget,
    update_budget,
    remove_budget
)


def authenticate_user(params):
    session_id = params.get("session_id")  # Gets session ID

    if not session_id:  # No session / not logged in, invalidate access
        return None, ({"message": "Authentication required"}, 401)

    session = get_session(session_id)

    if not session:  # Failed to get session from table
        return None, ({"message": "Invalid session"}, 401)

    user = find_user(session["user_id"])

    if not user or user["User_Status"] != "enabled":  # User account not disabled
        return None, ({"message": "Account unavailable"}, 403)

    extend_session(session_id)  # Extend session time by default 15 minutes

    return user, None  # Return user and no error


def can_view_budget(user, budget):
    if user["Type"] == "admin":
        return True

    if budget["Department_ID"] is not None:
        if budget["Department_ID"] != user["Department_ID"]:
            return False  # Users cannot access budget info if they do not have a department ID 

    if user["Type"] == "standard":
        if budget["Status"] != "open":
            return False  # User has access to budget info but the budget has been closed

    return True  # User can view the budget


def budget_admin(res_type, params):
    user, error = authenticate_user(params)

    if error:
        return error

    allowed_methods = {
        "context": "GET",
        "list": "GET",
        "get": "GET",
        "create": "POST",
        "update": "POST",
        "delete": "POST"
    }

    if res_type not in allowed_methods:
        return {"message": "Unknown operation"}, 404

    if request.method != allowed_methods[res_type]:
        return {"message": "Method not allowed"}, 405

    if res_type in ("create", "update", "delete"):
        if user["Type"] != "admin":
            return {"message": "Administrator access required"}, 403

    try:
        if res_type == "context":
            conn = get_connection()

            try:
                departments = conn.execute(
                    "SELECT ID, Name FROM Departments ORDER BY Name"
                ).fetchall()

                return {
                    "status": "success",
                    "role": user["Type"],
                    "departments": [
                        dict(row) for row in departments
                        if user["Type"] == "admin"
                        or row["ID"] == user["Department_ID"]
                    ]
                }

            finally:
                conn.close()

        if res_type == "list":
            budgets = list_budgets()

            budgets = [
                budget for budget in budgets
                if can_view_budget(user, budget)
            ]

            return {
                "status": "success",
                "budgets": budgets
            }

        if res_type == "create":
            budget_id = add_budget(params)

            return {
                "status": "success",
                "message": "Budget created",
                "budget_id": budget_id
            }, 201

        budget_id = int(params.get("budget_id", 0))

        if budget_id <= 0:
            raise ValueError("Invalid budget ID")

        budget = find_budget(budget_id)

        if not budget:
            return {"message": "Budget not found"}, 404

        if not can_view_budget(user, budget):
            return {"message": "Access denied"}, 403

        if res_type == "get":
            return {
                "status": "success",
                "budget": budget
            }

        if res_type == "update":
            if not update_budget(budget_id, params):
                return {"message": "Budget not found"}, 404

            return {
                "status": "success",
                "message": "Budget updated"
            }

        if res_type == "delete":
            if not remove_budget(budget_id):
                return {"message": "Budget not found"}, 404

            return {
                "status": "success",
                "message": "Budget deleted"
            }

    except (ValueError, TypeError, KeyError) as error:
        return {
            "status": "error",
            "message": str(error)
        }, 400