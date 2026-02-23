from flask import Blueprint, jsonify
from services.training_service import train_models_from_uploaded_csvs,generate_model_dashboard

training_controller = Blueprint("training_controller", __name__)

@training_controller.route("/train", methods=["POST"])
def train():
    results = train_models_from_uploaded_csvs()
    generate_model_dashboard(results=results)
    
    return jsonify({
        "message": "Training completed",
        "results": results
    })
