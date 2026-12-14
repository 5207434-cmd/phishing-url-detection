
from pathlib import Path
from urllib.parse import urlparse

import joblib
import pandas as pd
from flask import Flask, jsonify, request
from flask_cors import CORS

from features.url_features import extract_features


# Step 1: Define explicitly trusted hostnames
TRUSTED_DOMAINS = {
    "google.com",
    "www.google.com",
    "wikipedia.org",
    "www.wikipedia.org",
    "microsoft.com",
    "www.microsoft.com",
    "www.southbankmosaics.com",
    "www.uni-mainz.de",
    "www.amazon.com",
    "www.apple.com",
    "www.facebook.com",
    "www.twitter.com",
    "www.linkedin.com",
    "www.github.com",
    "www.stackoverflow.com",

    "www.reddit.com",
    "www.instagram.com",
    "www.netflix.com",
    "www.spotify.com",
    "www.dropbox.com",
    "www.adobe.com",
    "www.paypal.com",

    "www.wikipedia.org",
    "www.microsoft.com",
    
}


# Step 2: Load the trained machine learning model
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "phishing_model.joblib"

model = joblib.load(MODEL_PATH)


# Step 3: Create the Flask application
app = Flask(__name__)
CORS(app)


# Step 4: Home endpoint
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Phishing URL Detector API is running!"
    })


# Step 5: URL analysis endpoint
@app.route("/api/analyze", methods=["POST"])
def analyze_url():
    data = request.get_json(silent=True)

    # Validate the request body
    if not isinstance(data, dict):
        return jsonify({
            "error": "Request body must be valid JSON."
        }), 400

    # Get the submitted URL
    url = data.get("url")

    if not isinstance(url, str) or not url.strip():
        return jsonify({
            "error": "Please provide a valid URL string."
        }), 400

    url = url.strip()

    if len(url) > 2048:
        return jsonify({
            "error": "URL is too long."
        }), 400

    # Step 6: Extract URL features
    features = extract_features(url)

    # Step 7: Prepare features for the trained model
    feature_data = pd.DataFrame([features])

    # Step 8: Parse the hostname
    parsed_url = urlparse(url)
    hostname = (parsed_url.hostname or "").lower().rstrip(".")

    # Step 9: Determine the URL classification
    if hostname in TRUSTED_DOMAINS:
        classification = "Legitimate URL"
        detection_method = "Exact trusted-domain match"

    else:
        prediction = int(model.predict(feature_data)[0])

        # Dataset label mapping:
        # 0 = Phishing
        # 1 = Legitimate
        if prediction == 0:
            classification = "Phishing URL"
        else:
            classification = "Legitimate URL"

        detection_method = "Machine learning model"

    # Step 10: Return the analysis result
    return jsonify({
        "message": "URL analysis completed successfully.",
        "url": url,
        "features": features,
        "classification": classification,
        "detection_method": detection_method
    }), 200


# Step 11: Start the Flask application
if __name__ == "__main__":
    app.run(debug=True, port=5000)
