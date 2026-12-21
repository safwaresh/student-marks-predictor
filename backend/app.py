from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)  # 1. Allows requests from the frontend

# 2. Load the pre-trained model once when the server starts
model = joblib.load("model.pkl")

# 3. Health-check route to confirm the API is running
@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "Student Marks Prediction API is running"})

# 4. Main prediction API endpoint (accepts POST requests with JSON data)
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    # Validate and convert incoming values to numbers
    try:
        hours_studied = float(data["hours_studied"])
        attendance = float(data["attendance"])
        previous_score = float(data["previous_score"])
        sleep_hours = float(data["sleep_hours"])
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Invalid or missing input values"}), 400

# Scikit-learn expects a 2D array: [[feature1, feature2, feature3, feature4]]
    features = np.array([[hours_studied, attendance, previous_score, sleep_hours]])
    prediction = model.predict(features)[0]

    # Clamp score between 0 and 100
    predicted_marks = round(max(0.0, min(100.0, float(prediction))), 2)

# Return the result to the frontend as JSON
    return jsonify({"predicted_marks": predicted_marks})

# 5. Start the local development server on port 5000
if __name__ == "__main__":
    app.run(debug=True, port=5000)