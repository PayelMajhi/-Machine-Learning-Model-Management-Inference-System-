from flask import Blueprint, request, jsonify
from services.storage_service import save_uploaded_file

upload_controller = Blueprint("upload_controller", __name__)

@upload_controller.route("/upload/csvs", methods=["POST"])
def upload_csvs():
    if "files" not in request.files:
        return jsonify({"error": "No files provided"}), 400

    files = request.files.getlist("files")
    if not files:
        return jsonify({"error": "Empty file list"}), 400

    saved_files = []

    for file in files:
        if not file.filename.endswith(".csv"):
            continue
        path = save_uploaded_file(file)
        saved_files.append(file.filename)

    return jsonify({
        "message": "Files uploaded successfully",
        "files": saved_files
    })
