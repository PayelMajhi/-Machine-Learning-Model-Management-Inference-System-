import os
import joblib

MODEL_DIR = "saved_models"
_cache = {}

def list_models():
    return [f.replace(".joblib","") for f in os.listdir(MODEL_DIR)]

def load_model(name):
    if name not in _cache:
        path = f"{MODEL_DIR}/{name}.joblib"
        if not os.path.exists(path):
            raise ValueError("Model not found")
        _cache[name] = joblib.load(path)
    return _cache[name]

def predict_energy(name, protein, fat, carbs, fiber):
    model = load_model(name)
    X = [[protein, fat, carbs, fiber]]
    return round(float(model.predict(X)[0]), 2)
