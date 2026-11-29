
from flask import Blueprint, request, jsonify, current_app
from validators import validate_prediction_payload
from predictor import (
    FEATURE_COLUMNS, NUMERIC_FIELDS, SUPPORTED_CATEGORIES, predict_price
)

# Create a Blueprint for our API routes
api = Blueprint("api", __name__)


# Home endpoint
@api.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Laptop Price Estimator API is running!",
        "status": "success"
    }), 200


# Health check endpoint
@api.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "message": "Backend is working correctly"
    }), 200


@api.route("/options", methods=["GET"])
def prediction_options():
    return jsonify({
        "status": "success",
        "options": SUPPORTED_CATEGORIES
    }), 200


# Prediction endpoint
@api.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)
    validated_data, error = validate_prediction_payload(
        data, FEATURE_COLUMNS, NUMERIC_FIELDS, SUPPORTED_CATEGORIES
    )

    if error:
        return jsonify({
            "status": "error",
            "error": error
        }), 400

    try:
        predicted_price = predict_price(validated_data)
    except Exception:
        current_app.logger.exception("Model prediction failed")
        return jsonify({
            "status": "error",
            "error": "The model could not generate a prediction"
        }), 500

    return jsonify({
        "status": "success",
        "estimated_price_ngn": round(predicted_price, 2),
        "currency": "NGN"
    }), 200