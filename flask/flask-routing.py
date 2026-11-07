import os

from flask import Flask, send_from_directory
# The  send_from_directory The `send_from_directory` function in Flask is used to serve files from a specific directory on the server. 
#  The flask module is a small web framework for Python that allows developers to build web applications quickly. 

app = Flask(__name__) # Create a Flask application instance (app)

# The web assets live one level above this file, in the project's web/ folder.
WEB_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "web"))


@app.route("/") # define a route at localhost:5000/ that serves the index.html file from the web directory
def index():
    return send_from_directory(WEB_DIR, "index.html")


@app.route("/web/<path:filename>")
def web_file(filename):
    return send_from_directory(WEB_DIR, filename)

@app.route("/backend/<folder:resource>/<path:endpoint>/") # define a route at localhost:5000/api/<folder>/<filename> that serves files from the web/api/ folder
def backend_handler(resource, endpoint, params):
   return "This is a placeholder"


if __name__ == "__main__":
    app.run(debug=True)
