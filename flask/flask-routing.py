import os
import sys
from urllib.parse import urlsplit
import pathlib
from pathlib import Path
PROJECT_ROOT = str(Path(__file__).resolve().parent.parent) # https://stackoverflow.com/questions/78466287/python-directory-settings-path-file-resolve-parent

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT) # https://www.geeksforgeeks.org/python/sys-path-in-python/

from flask import Flask, request, jsonify, send_from_directory, redirect, session, render_template, make_response
from backend.dispatch import handle as backend_handle
from backend.database.database import get_session, get_user_by_id, extend_session

WEB_DIR = os.path.join(PROJECT_ROOT, "web")
app = Flask(__name__, template_folder=WEB_DIR)
app.secret_key = "bb4a3a34f670e01e227a3c0eaa5cb36bfd68d2806d5ea7b6492c8728c2e8fbef" # random 64 character gex got to https://randomkeygen.com/random-hex to generate a new one (default settings on page open)


def current_user():
    session_id = session.get("session_id")
    record = get_session(session_id) if session_id else None
    user = get_user_by_id(record["user_id"]) if record else None
    if not user or user["User_Status"] != "enabled":
        session.clear()
        return None
    extend_session(session_id)
    return user


@app.before_request
def protect_requests():
    if any(key in request.args for key in ("session_ID", "session_id")):
        return jsonify({"message": "Session IDs are not accepted in URLs"}), 400

    # Require same-origin POST requests to prevent cross-site form submissions.
    if request.method == "POST":
        source = request.headers.get("Origin") or request.headers.get("Referer", "")
        origin = urlsplit(source)
        target = urlsplit(request.host_url)
        if (origin.scheme, origin.netloc) != (target.scheme, target.netloc):
            return jsonify({"message": "Invalid request origin"}), 403


@app.route("/")
def index():
    return redirect("/web/index.html")


@app.route("/web/<path:filename>")
def web_file(filename):
    if filename.endswith(".html") and filename != "init/login.html":
        user = current_user()
        if not user:
            return redirect("/web/init/login.html")
        if filename == "team-leader.html":
            if user["Type"] != "team_leader" or user["Department_ID"] is None:
                return "Team leader access required", 403
        if (filename == "admin.html" or filename.startswith("admin/")) and user["Type"] != "admin":
            management_pages = {
                "admin/users.html", "admin/user.html",
                "admin/user-create.html", "admin/user-edit.html"
            }
            if user["Type"] == "team_leader" and user["Department_ID"] is not None:
                if filename == "admin.html":
                    return redirect("/web/team-leader.html")
                if filename not in management_pages:
                    return "Administrator access required", 403
            else:
                return "Administrator access required", 403
    return send_from_directory(WEB_DIR, filename)


@app.route("/web/index.html")
def login_destination():
    user = current_user()
    if not user:
        return redirect("/web/init/login.html")
    response = make_response(render_template(
        "index.html", role=user["Type"],
        has_department=user["Department_ID"] is not None
    ))
    response.headers["Cache-Control"] = "no-store"
    return response


@app.route("/backend/<resource>/<res_type>", methods=["GET", "POST"], strict_slashes=False)
def backend_handler(resource, res_type):
    if request.method == "GET":
        params = request.args.to_dict()
    elif request.is_json:
        body = request.get_json(silent=True)
        params = body if isinstance(body, dict) else {}
    else:
        params = request.form.to_dict()

    if "session_id" in params or "session_ID" in params:
        return jsonify({"message": "Use cookie authentication"}), 400

    result = backend_handle(resource, res_type, params)

    if isinstance(result, tuple):
        body, status = result
        if isinstance(body, (dict, list)):
            return jsonify(body), status
        return body, status
    if isinstance(result, (dict, list)):
        return jsonify(result)
    return result


if __name__ == "__main__":
    app.run(debug=os.getenv("ESA_DEBUG") == "1")
