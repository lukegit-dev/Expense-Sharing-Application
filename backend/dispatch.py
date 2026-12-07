from backend.login import login as _login
from backend.logout import logout as _logout
from backend.user_admin import user_admin as _user_admin

from backend.database.database import (
    extend_session,
    delete_session
)


def handle(resource, res_type, params):
    params = params or {}

    handlers = {
        "login": _login,
        "logout": _logout,
        "users": _user_admin
    }

    handler = handlers.get(resource)

    if handler is None:
        return {
            "message": f"Resource '{resource}' not found"
        }, 404

    session_id = params.get("session_id")

    if session_id and resource != "users":
        extend_session(session_id)

    result = handler(res_type, params)

    if resource == "logout" and session_id:
        delete_session(session_id)

    return result