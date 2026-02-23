import os
import pandas as pd

NUTRIENTS = {
    1008: "energy_kcal",
    2047: "energy_kj",
    1003: "protein",
    1004: "fat",
    1005: "carbs",
    1079: "fiber"
}

def load_uploaded_csvs(data_path):
    data = {}
    for file in os.listdir(data_path):
        if file.endswith(".csv"):
            name = file.replace(".csv", "")
            data[name] = pd.read_csv(
                os.path.join(data_path, file),
                low_memory=False
            )
    return data


def build_training_dataset_from_uploads(data_path):
    data = load_uploaded_csvs(data_path)

    df = (
        data["food_nutrient"]
        .merge(data["food"], on="fdc_id")
        .merge(data["foundation_food"], on="fdc_id")
    )

    df = df[["fdc_id", "nutrient_id", "amount"]]
    df = df[df["nutrient_id"].isin(NUTRIENTS)]

    pivot = df.pivot_table(
        index="fdc_id",
        columns="nutrient_id",
        values="amount",
        aggfunc="mean"
    )

    pivot[1008] = pivot.get(1008, 0) + pivot.get(2047, 0) / 4.184
    pivot = pivot.drop(columns=[2047], errors="ignore")
    pivot = pivot.rename(columns=NUTRIENTS)
    pivot = pivot.fillna(0)
    pivot = pivot[pivot["energy_kcal"] > 0]

    return pivot
