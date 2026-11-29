from pathlib import Path

import joblib
import pandas as pd


MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "model"
    / "laptop_price_model.pkl"
)

FEATURE_COLUMNS = [
    "Company",
    "Product",
    "TypeName",
    "Inches",
    "ScreenResolution",
    "Cpu",
    "Ram",
    "Memory",
    "Gpu",
    "OpSys",
    "Weight",
]

model = joblib.load(MODEL_PATH)


def predict_price(laptop_data):
    input_data = pd.DataFrame(
        [laptop_data],
        columns=FEATURE_COLUMNS
    )

    prediction = model.predict(input_data)[0]

    return float(prediction)