import os
import sys

from flask import Flask, request, jsonify, send_from_directory, render_template


PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
    from backend.dispatch import handle as backend_handle

WEB_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "web"))

app = Flask(__name__, template_folder=WEB_DIR)

@app.route("/")
def index():
    return send_from_directory(WEB_DIR, "index.html")


@app.route("/web/<path:filename>")
def web_file(filename):
    return send_from_directory(WEB_DIR, filename)


@app.route("/web/index.html")
def login_destination():
    session_id = request.args.get("session_ID")

    return render_template(
        "index.html",
        session_ID=session_id
    )


@app.route("/backend/<resource>/<res_type>", methods=["GET", "POST"], strict_slashes=False)
def backend_handler(resource, res_type):
    if request.method == "GET":
        params = request.args.to_dict()
    else:
        params = {}
        if request.is_json:
            body = request.get_json(silent=True)
            if isinstance(body, dict):
                params = {**params, **body}
        elif request.form:
            params = request.form.to_dict()

    if resource == "auth" and request.method != "POST":
        return jsonify({"status": "error", "message": "Method not allowed: Use POST."}), 405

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
    app.run(debug=True)
