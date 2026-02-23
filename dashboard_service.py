import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

from services.data_service import build_training_dataset_from_uploads

DASHBOARD_DIR = "dashboards"

def ensure_dirs():
    os.makedirs(f"{DASHBOARD_DIR}/data", exist_ok=True)
    os.makedirs(f"{DASHBOARD_DIR}/models", exist_ok=True)



def generate_dataset_dashboard(data_path):
    ensure_dirs()
    df = build_training_dataset_from_uploads(data_path)

    plt.figure(figsize=(6,4))
    sns.histplot(df["energy_kcal"], bins=50)
    plt.title("Calories Distribution")
    plt.tight_layout()
    plt.savefig(f"{DASHBOARD_DIR}/data/calories_distribution.png")
    plt.close()

  
    plt.figure(figsize=(6,4))
    plt.scatter(df["fat"], df["energy_kcal"], alpha=0.4, label="Fat")
    plt.scatter(df["carbs"], df["energy_kcal"], alpha=0.4, label="Carbs")
    plt.scatter(df["protein"], df["energy_kcal"], alpha=0.4, label="Protein")
    plt.legend()
    plt.xlabel("Macronutrient (g)")
    plt.ylabel("Calories (kcal)")
    plt.title("Macros vs Calories")
    plt.tight_layout()
    plt.savefig(f"{DASHBOARD_DIR}/data/macros_vs_calories.png")
    plt.close()


    plt.figure(figsize=(6,4))
    sns.heatmap(df[["protein","fat","carbs","fiber","energy_kcal"]].corr(),
                annot=True, cmap="viridis")
    plt.title("Nutrient Correlation")
    plt.tight_layout()
    plt.savefig(f"{DASHBOARD_DIR}/data/correlation_heatmap.png")
    plt.close()

    return [
        "calories_distribution.png",
        "macros_vs_calories.png",
        "correlation_heatmap.png"
    ]


def generate_model_dashboard(results):
    ensure_dirs()

    df = pd.DataFrame(results).T

    # Model comparison bar chart
    plt.figure(figsize=(6,4))
    df["r2"].plot(kind="bar")
    plt.ylabel("R2 Score")
    plt.title("Model Comparison (R2)")
    plt.tight_layout()
    plt.savefig("dashboards/models/model_comparison.png")
    plt.close()