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

    return user, None