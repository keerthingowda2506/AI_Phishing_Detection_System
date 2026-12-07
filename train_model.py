
import pandas as pd
import joblib
import os

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from utils.feature_extraction import extract_features


print("Loading dataset...")

# Load cleaned dataset
data = pd.read_csv("dataset/cleaned_phishing_urls.csv")

# Extract features from every URL
print("Extracting URL features...")

features = data["url"].apply(extract_features)

X = pd.DataFrame(features.tolist())
y = data["label"]

print("Feature extraction completed!")
print("Total records:", len(X))
print("Total features:", len(X.columns))

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# Create Random Forest model
print("\nTraining Random Forest model...")

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=20,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)

# Train model
model.fit(X_train, y_train)

print("Model training completed!")

# Make predictions
predictions = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, predictions)

print("\nMODEL EVALUATION")
print("-------------------------")

print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=["Legitimate", "Phishing"]
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Save trained model and feature names
os.makedirs("models", exist_ok=True)

joblib.dump(
    {
        "model": model,
        "feature_names": list(X.columns)
    },
    "models/phishing_model.pkl"
)

print("\nModel saved successfully!")
print("Location: models/phishing_model.pkl")