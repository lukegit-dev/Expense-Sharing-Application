from flask import request

from backend.database.database import (
    get_session,
    extend_session
)

from backend.database.users import (
    list_users,
    find_user,
    add_user,
    update_user,
    remove_user
)


def authenticate_admin(params):
    """Validate the session and administrator permissions."""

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

    if user["Type"] != "admin":
        return None, (
            {"message": "Administrator access required"}, 403
        )

    extend_session(session_id)

    return user, Nonefrom flask import request

def user_admin(res_type, params):
    """Handle authenticated user administration requests."""

    params = params or {}

    admin, error = authenticate_admin(params)

    if error:
        return error

    allowed_methods = {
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
        if res_type == "list":
            return {
                "status": "success",
                "users": list_users()
            }

        if res_type == "create":
            user_id = add_user(params)

            return {
                "status": "success",
                "message": "User created",
                "user_id": user_id
            }, 201

        user_id = int(params.get("user_id", 0))

        if user_id <= 0:
            raise ValueError("Invalid user ID")

        if res_type == "get":
            user = find_user(user_id)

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
                actor_id=admin["ID"]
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
                actor_id=admin["ID"]
            )

            if not deleted:
                return {"message": "User not found"}, 404

            return {
                "status": "success",
                "message": "User deleted"
            }

    except (ValueError, TypeError) as error:
        return {
            "status": "error",
            "message": str(error)
        }, 400