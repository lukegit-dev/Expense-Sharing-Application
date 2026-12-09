from flask import session
from backend.login import login as _login
from backend.logout import logout as _logout
from backend.user_admin import user_admin as _user_admin
from backend.expenses import expense as _expense


def handle(resource, res_type, params):
    params = dict(params or {})

    handlers = {
        "login": _login,
        "logout": _logout,
        "users": _user_admin,
        "expenses": _expense
    }

    handler = handlers.get(resource)
    if handler is None:
        return {"message": f"Resource '{resource}' not found"}, 404

    # Only the server-side dispatcher supplies the authentication ID.
    params.pop("session_ID", None)
    params["session_id"] = session.get("session_id")

    return handler(res_type, params)
