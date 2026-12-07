from flask import request, session, redirect
from backend.database.database import delete_session


def logout(res_type, params):
    if request.method != "POST":
        return {"message": "Logout requires POST"}, 405

    session_id = session.get("session_id")
    if session_id:
        delete_session(session_id)

    session.clear()
    return redirect("/web/init/login.html", code=303)
