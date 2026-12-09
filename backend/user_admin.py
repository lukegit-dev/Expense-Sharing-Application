from flask import request

from backend.database.database import (
    get_session,
    extend_session,
    get_connection
)

from backend.database.users import (
    list_users,
    find_user,
    add_user,
    update_user,
    remove_user
)


def authenticate_manager(params):
    """Validate the session and user management permissions."""

    session_id = params.get("session_id")

    if not session_id:
        return None, (
            {"message": "Authentication required"}, 401
        )

    session = get_session(session_id)

    if not session:
        return None, (
            {"message": "Invalid or expired session"}, 401
        )

    user = find_user(session["user_id"])

    if not user or user["User_Status"] != "enabled":
        return None, (
            {"message": "Account unavailable"}, 403
        )

    if user["Type"] not in ("admin", "team_leader"):
        return None, (
            {"message": "User management access required"}, 403
        )

    if user["Type"] == "team_leader" and user["Department_ID"] is None:
        return None, (
            {"message": "No department assigned"}, 403
        )

    extend_session(session_id)

    return user, None

def user_admin(res_type, params):
    """Handle authenticated user administration requests."""

    params = params or {}

    actor, error = authenticate_manager(params)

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

    try:
        if res_type == "context":
            conn = get_connection()
            try:
                if actor["Type"] == "admin":
                    rows = conn.execute(
                        "SELECT ID, Name FROM Departments ORDER BY Name"
                    ).fetchall()
                else:
                    rows = conn.execute(
                        "SELECT ID, Name FROM Departments WHERE ID = ?",
                        (actor["Department_ID"],)
                    ).fetchall()
                return {
                    "status": "success",
                    "actor": {key: actor[key] for key in ("ID", "Type", "Department_ID")},
                    "departments": [dict(row) for row in rows]
                }
            finally:
                conn.close()

        if res_type == "list":
            return {
                "status": "success",
                "users": list_users(actor_id=actor["ID"])
            }

        if res_type == "create":
            user_id = add_user(params, actor_id=actor["ID"])

            return {
                "status": "success",
                "message": "User created",
                "user_id": user_id
            }, 201

        user_id = int(params.get("user_id", 0))

        if user_id <= 0:
            raise ValueError("Invalid user ID")

        if res_type == "get":
            user = find_user(user_id, actor_id=actor["ID"])

            if not user:
                return {"message": "User not found"}, 404

            return {
                "status": "success",
                "user": user
            }

        if res_type == "update":
            updated = update_user(
                user_id,
                params,
                actor_id=actor["ID"]
            )

            if not updated:
                return {"message": "User not found"}, 404

            return {
                "status": "success",
                "message": "User updated"
            }

        if res_type == "delete":
            deleted = remove_user(
                user_id,
                actor_id=actor["ID"]
            )

            if not deleted:
                return {"message": "User not found"}, 404

            return {
                "status": "success",
                "message": "User deleted"
            }

    except PermissionError as error:
        return {"status": "error", "message": str(error)}, 403

    except (ValueError, TypeError) as error:
        return {
            "status": "error",
            "message": str(error)
        }, 400