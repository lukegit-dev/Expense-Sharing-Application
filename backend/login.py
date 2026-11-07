import uuid

from .database.database import (
    get_user_by_identifier,
    validate_user,
    create_session,
)


def login(res_type, params):
    params = params or {}

    # Support username+password and email+password modes.
    identifier = params.get("username") or params.get("email")
    password = params.get("password")

    user = validate_user(identifier, password) if identifier is not None else None
    if not user:
        return {"status": "error", "message": "Invalid credentials"}

    session_id = create_session(user.get("ID"))

    return {
        "status": "success",
        "message": "Login successful",
        "session_id": session_id,
        "user": {
            "id": user.get("ID"),
            "name": user.get("Name"),
            "email": user.get("Email"),
            "title": user.get("Title"),
            "title_m": user.get("Title_M"),
            "type": user.get("Type"),
            "department_id": user.get("Department_ID"),
            "user_status": user.get("User_Status"),
        },
    }
