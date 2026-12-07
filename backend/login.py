from flask import request, redirect, url_for, session
from .database.database import validate_user, create_session, delete_session


def login(res_type, params):
    if request.method != "POST":
        return {"status": "error", "message": "Login requires POST"}, 405

    if any(k in request.args for k in ("password", "email", "username")):
        return {"status": "error", "message": "Credentials must not be sent in URLs"}, 400

    params = params or {}
    identifier = params.get("username") or params.get("email")
    password = params.get("password")

    if not isinstance(identifier, str) or not isinstance(password, str):
        return {"status": "error", "message": "Invalid credentials"}, 401

    user = validate_user(identifier, password)
    if not user:
        return {"status": "error", "message": "Invalid credentials"}, 401

    old_session = session.get("session_id")
    if old_session:
        delete_session(old_session)

    session.clear()
    session["session_id"] = create_session(user["ID"])

    return redirect(url_for("login_destination"), code=303)
