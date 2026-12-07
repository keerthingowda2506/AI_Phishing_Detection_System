
import joblib
import pandas as pd

from utils.feature_extraction import extract_features


# Load the trained model
MODEL_PATH = "models/phishing_model.pkl"

model_data = joblib.load(MODEL_PATH)

model = model_data["model"]
feature_names = model_data["feature_names"]


def predict_url(url):

    # Extract features from the entered URL
    features = extract_features(url)

    # Convert features into a DataFrame
    input_data = pd.DataFrame(
        [features],
        columns=feature_names
    )

    # Predict the class
    prediction = model.predict(input_data)[0]

    # Get estimated phishing probability
    probabilities = model.predict_proba(input_data)[0]

    phishing_index = list(model.classes_).index(1)
    risk_score = probabilities[phishing_index] * 100

    # Prepare the result
    if prediction == 1:
        result = "Phishing"
    else:
        result = "Legitimate"

    return {
        "url": url,
        "result": result,
        "risk_score": round(risk_score, 2)
    }
