try:
    from backend.database.database import delete_session
except ImportError:
    from database.database import delete_session


def logout(res_type, params):
    params = params or {}
    session_id = params.get("session_id")
    if session_id:
        try:
            delete_session(session_id)
        except Exception:
            pass
    return {
        "status": "success",
        "message": "Logout successful",
        "session_id": session_id,
    }
