
import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from utils.feature_extraction import extract_features


print("PHISHGUARD AI - MODEL EVALUATION")
print("--------------------------------")

# Step 1: Load the cleaned dataset
print("\nLoading dataset...")

data = pd.read_csv("dataset/cleaned_phishing_urls.csv")

# Step 2: Extract URL features
print("Extracting URL features...")

features = data["url"].apply(extract_features)

X = pd.DataFrame(features.tolist())
y = data["label"]

# Step 3: Recreate the original testing split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Step 4: Load the already trained model
print("\nLoading trained model...")

saved_data = joblib.load("models/phishing_model.pkl")

model = saved_data["model"]
feature_names = saved_data["feature_names"]

# Keep the same feature order used during training
X_test = X_test[feature_names]

# Step 5: Predict test data
print("Predicting test data...")

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

report = classification_report(
    y_test,
    predictions,
    target_names=["Legitimate", "Phishing"],
    output_dict=True
)

print("\nMODEL PERFORMANCE")
print("-------------------------")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")

print(classification_report(
    y_test,
    predictions,
    target_names=["Legitimate", "Phishing"]
))

# Create output folder
os.makedirs("evaluation_results", exist_ok=True)

# Step 6: Generate confusion matrix heatmap
cm = confusion_matrix(y_test, predictions)

plt.figure(figsize=(8, 6))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Legitimate", "Phishing"],
    yticklabels=["Legitimate", "Phishing"]
)

plt.title("PhishGuard AI - Confusion Matrix")
plt.xlabel("Predicted Label")
plt.ylabel("Actual Label")
plt.tight_layout()

plt.savefig(
    "evaluation_results/confusion_matrix.png",
    dpi=300
)

plt.close()


# Step 7: Generate performance metrics chart

# Use the Phishing class metrics
metrics = {
    "Accuracy": accuracy,
    "Phishing Precision": report["Phishing"]["precision"],
    "Phishing Recall": report["Phishing"]["recall"],
    "Phishing F1-Score": report["Phishing"]["f1-score"]
}

plt.figure(figsize=(11, 6))

bars = plt.bar(
    metrics.keys(),
    [value * 100 for value in metrics.values()]
)

plt.title("PhishGuard AI - Model Performance")
plt.ylabel("Score (%)")
plt.ylim(0, 100)

plt.xticks(rotation=10)

for bar, value in zip(bars, metrics.values()):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1,
        f"{value * 100:.2f}%",
        ha="center"
    )

plt.tight_layout()

plt.savefig(
    "evaluation_results/performance_metrics.png",
    dpi=300
)

plt.close()

print("\nEvaluation graphs generated successfully!")

print("Saved files:")
print("1. evaluation_results/confusion_matrix.png")
print("2. evaluation_results/performance_metrics.png")
