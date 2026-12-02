import uuid
from flask import request, redirect, url_for

from .database.database import (
    get_user_by_identifier,
    validate_user,
    create_session,
)


def login(res_type, params):
    if request.method != "POST":
        return {"status": "error", "message": "Login requires a POST request"}, 405

    if any(k in request.args for k in ("password", "email", "username")):
        return {"status": "error", "message": "Credentials must not be sent in URL parameters"}, 400
    
    params = params or {}

    # Support username+password and email+password modes.
    identifier = params.get("username") or params.get("email")
    password = params.get("password")

    user = validate_user(identifier, password) if identifier is not None else None
    if not user:
        return {"status": "error", "message": "Invalid credentials"}

    session_id = create_session(user.get("ID"))

    return redirect(
        url_for("login_destination", session_ID=session_id)
    )
    """return {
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
    }"""
