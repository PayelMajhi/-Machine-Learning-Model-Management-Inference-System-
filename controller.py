from flask import Blueprint, send_from_directory


controller = Blueprint("controller", __name__)

@controller.route("/ui")
def ui():
    return send_from_directory("frontend", "index.html")

@controller.route("/ui/<path:path>")
def static_files(path):
    return send_from_directory("frontend", path)