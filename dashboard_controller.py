from flask import Blueprint, jsonify, send_from_directory
from services.dashboard_service import generate_dataset_dashboard
from services.storage_service import get_uploaded_data_path

dashboard_controller = Blueprint("dashboard_controller", __name__)

@dashboard_controller.route("/dashboard/data", methods=["POST"])
def data_dashboard():
    data_path = get_uploaded_data_path()
    files = generate_dataset_dashboard(data_path)

    return jsonify({
        "message": "Dataset dashboards created",
        "plots": files
    })


@dashboard_controller.route("/dashboard/data/<filename>", methods=["GET"])
def get_data_plot(filename):
    return send_from_directory("dashboards/data", filename)


@dashboard_controller.route("/dashboard/models/<filename>", methods=["GET"])
def get_model_plot(filename):
    return send_from_directory("dashboards/models", filename)
