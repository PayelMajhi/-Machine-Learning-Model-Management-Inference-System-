from flask import Blueprint, request, jsonify
from services.model_service import predict_energy, list_models

inference_controller = Blueprint("inference_controller", __name__)

@inference_controller.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@inference_controller.route("/models", methods=["GET"])
def models():
    return jsonify({"available_models": list_models()})

@inference_controller.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    required = ["protein", "fat", "carbs", "fiber"]

    if not data or not all(k in data for k in required):
        return jsonify({"error": "Invalid input"}), 400

    model = data.get("model", "ridge")
    energy = predict_energy(
        model,
        data["protein"],
        data["fat"],
        data["carbs"],
        data["fiber"]
    )

    return jsonify({
        "model_used": model,
        "predicted_energy_kcal": energy
    })
