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

NUMERIC_FIELDS = {"Inches", "Ram", "Weight"}
CATEGORICAL_FIELDS = [
    "Company",
    "TypeName",
    "ScreenResolution",
    "Cpu",
    "Memory",
    "Gpu",
    "OpSys",
]

model = joblib.load(MODEL_PATH)

encoder = (
    model.named_steps["preprocessor"]
    .named_transformers_["cat"]
    .named_steps["encoder"]
)

SUPPORTED_CATEGORIES = {
    field: tuple(str(value) for value in values)
    for field, values in zip(CATEGORICAL_FIELDS, encoder.categories_)
}


def predict_price(laptop_data):
    input_data = pd.DataFrame(
        [laptop_data],
        columns=FEATURE_COLUMNS
    )

    prediction = model.predict(input_data)[0]

    return float(prediction)
