import math


NUMERIC_FIELDS = {"Inches", "Ram", "Weight"}


def validate_prediction_payload(data, required_fields):
    if data is None:
        return None, "Invalid or missing JSON data"

    if not isinstance(data, dict):
        return None, "Request data must be a JSON object"

    if not data:
        return None, "No data provided"

    missing_fields = [
        field for field in required_fields
        if field not in data
    ]

    if missing_fields:
        return None, "Missing required fields: " + ", ".join(missing_fields)

    for field in required_fields:
        value = data[field]

        if field in NUMERIC_FIELDS:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                return None, f"{field} must be a number"

            if not math.isfinite(value) or value <= 0:
                return None, f"{field} must be a positive, finite number"

        elif not isinstance(value, str) or not value.strip():
            return None, f"{field} must be a non-empty string"

    return data, None