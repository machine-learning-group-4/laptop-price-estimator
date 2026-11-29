import math


def _normalise_number(field, value):
    if isinstance(value, bool):
        return None, f"{field} must be a number"

    if isinstance(value, str):
        value = value.strip()
        suffixes = {
            "Ram": "gb",
            "Weight": "kg",
            "Inches": "inches",
        }
        suffix = suffixes.get(field)
        if suffix and value.casefold().endswith(suffix):
            value = value[:-len(suffix)].strip()

    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        return None, f"{field} must be a number"

    if not math.isfinite(number) or number <= 0:
        return None, f"{field} must be a positive, finite number"

    if field == "Ram":
        if not number.is_integer():
            return None, "Ram must be a whole number of GB"
        return int(number), None

    return number, None


def validate_prediction_payload(
    data,
    required_fields,
    numeric_fields,
    supported_categories,
):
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

    unexpected_fields = [
        field for field in data
        if field not in required_fields
    ]
    if unexpected_fields:
        return None, "Unexpected fields: " + ", ".join(unexpected_fields)

    normalized_data = data.copy()

    for field in required_fields:
        value = normalized_data[field]

        if field in numeric_fields:
            normalized_value, error = _normalise_number(field, value)
            if error:
                return None, error
            normalized_data[field] = normalized_value
            continue

        if not isinstance(value, str) or not value.strip():
            return None, f"{field} must be a non-empty string"

        normalized_value = value.strip()
        allowed_values = supported_categories.get(field)
        if allowed_values is not None and normalized_value not in allowed_values:
            return None, (
                f"Unsupported value for {field}. "
                "Choose one of the available options."
            )

        normalized_data[field] = normalized_value

    return normalized_data, None
