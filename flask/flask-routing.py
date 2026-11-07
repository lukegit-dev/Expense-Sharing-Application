import os

from flask import Flask, request, jsonify, abort, send_from_directory
from flask_login import LoginManager
import backend.login as web_login
import backend.logout as web_logout
app = Flask(__name__)
login_manager = LoginManager()
login_manager.init_app(app)

# Static web assets live one level above this file, in the project's web/ folder.
WEB_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "web"))
API_DIR = os.path.join(WEB_DIR, "api")









@app.route("/")
def index():
    return send_from_directory(WEB_DIR, "index.html")


@app.route("/web/<path:filename>")
def web_file(filename):
    return send_from_directory(WEB_DIR, filename)


@app.route("/api/<folder>/<path:filename>")
def api_file(folder, filename):
    base = os.path.abspath(os.path.join(API_DIR, folder))
    # Prevent path traversal outside the api folder.
    if os.path.commonpath([API_DIR, base]) != API_DIR:
        abort(404)
    return send_from_directory(base, filename)


@app.route("/backend/<resource>/<res_type>", methods=["GET", "POST"], strict_slashes=False)
def backend_handler(resource, res_type):
    # Collect parameters from query string and/or JSON body.
    params = request.args.to_dict()
    if request.is_json:
        body = request.get_json(silent=True)
        if isinstance(body, dict):
            params = {**params, **body}

    # Map resource to handler function.
    backend_functions = {
        "login": web_login,
        "logout": web_logout
    }
    handler = backend_functions.get(resource)
    if handler is None:
        return jsonify({"message": f"Resource '{resource}' not found"}), 404

    result = handler(res_type, params)
    if isinstance(result, (dict, list)):
        return jsonify(result)
    return result


if __name__ == "__main__":
    app.run(debug=True)
