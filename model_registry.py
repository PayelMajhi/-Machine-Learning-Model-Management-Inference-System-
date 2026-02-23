import os
import joblib

MODEL_DIR = "saved_models"

# Human-readable metadata for each model
MODEL_METADATA = {
    "linear_regression": {
        "type": "Linear Regression",
        "regularization": "None",
        "features": ["protein", "fat", "carbs", "fiber"]
    },
    "ridge": {
        "type": "Ridge Regression",
        "regularization": "L2",
        "features": ["protein", "fat", "carbs", "fiber"]
    },
    "lasso": {
        "type": "Lasso Regression",
        "regularization": "L1",
        "features": ["protein", "fat", "carbs", "fiber"]
    },
    "elastic_net": {
        "type": "Elastic Net",
        "regularization": "L1 + L2",
        "features": ["protein", "fat", "carbs", "fiber"]
    }
}

_loaded_models = {}

def list_models():
    return list(MODEL_METADATA.keys())

def get_metadata():
    return MODEL_METADATA

def load_model(name):
    if name not in MODEL_METADATA:
        raise ValueError("Model not found")

    if name not in _loaded_models:
        path = os.path.join(MODEL_DIR, f"{name}.joblib")
        _loaded_models[name] = joblib.load(path)

    return _loaded_models[name]
