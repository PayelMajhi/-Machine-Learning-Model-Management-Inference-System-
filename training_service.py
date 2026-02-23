import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import cross_val_predict
from sklearn.metrics import r2_score, mean_squared_error
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet

from services.data_service import build_training_dataset_from_uploads
from services.storage_service import get_uploaded_data_path

MODEL_DIR = "saved_models"

MODELS = {
    "linear_regression": LinearRegression(),
    "ridge": Ridge(alpha=1.0),
    "lasso": Lasso(alpha=0.01),
    "elastic_net": ElasticNet(alpha=0.01, l1_ratio=0.5)
}



def train_models_from_uploaded_csvs():
    data_path = get_uploaded_data_path()
    pivot = build_training_dataset_from_uploads(data_path)

    X = pivot[['protein', 'fat', 'carbs', 'fiber']]
    y = pivot['energy_kcal']

    os.makedirs(MODEL_DIR, exist_ok=True)
    results = {}

    for name, reg in MODELS.items():
        pipe = Pipeline([
            ("scaler", StandardScaler()),
            ("model", reg)
        ])

        y_pred = cross_val_predict(pipe, X, y, cv=5)

        r2 = r2_score(y, y_pred)
        rmse = np.sqrt(mean_squared_error(y, y_pred))

        pipe.fit(X, y)
        joblib.dump(pipe, f"{MODEL_DIR}/{name}.joblib")

        results[name] = {
            "r2": round(float(r2), 4),
            "rmse": round(float(rmse), 2),
            "samples": len(X)
        }

    return results




def generate_model_dashboard(results):
    df = pd.DataFrame(results).T

    # Model comparison bar chart
    plt.figure(figsize=(6,4))
    df["r2"].plot(kind="bar")
    plt.ylabel("R2 Score")
    plt.title("Model Comparison (R2)")
    plt.tight_layout()
    plt.savefig("dashboards/models/model_comparison.png")
    plt.close()
