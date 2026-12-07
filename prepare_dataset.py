
import pandas as pd

# Load the original dataset
file_path = "dataset/Mapping_File.xlsx"
data = pd.read_excel(file_path)

print("Original dataset:", data.shape)

# Keep only the columns needed for machine learning
data = data[["url", "label"]].copy()

# Remove empty values
data = data.dropna(subset=["url", "label"])

# Clean URL text
data["url"] = data["url"].astype(str).str.strip()

# Remove empty URLs
data = data[data["url"] != ""]

# Keep only valid labels: 0 and 1
data = data[data["label"].isin([0, 1])]

# Find URLs that have conflicting labels
label_counts = data.groupby("url")["label"].nunique()
conflicting_urls = label_counts[label_counts > 1].index

print("URLs with conflicting labels:", len(conflicting_urls))

# Remove URLs with conflicting labels
data = data[~data["url"].isin(conflicting_urls)]

# Remove duplicate URL records
data = data.drop_duplicates(subset=["url"])

# Save the cleaned dataset
output_path = "dataset/cleaned_phishing_urls.csv"
data.to_csv(output_path, index=False)

print("\nDATASET CLEANING COMPLETED!")
print("Cleaned dataset size:", data.shape)

print("\nLABEL COUNTS:")
print(data["label"].value_counts().sort_index())

print("\nLABEL MEANING:")
print("0 = Legitimate website")
print("1 = Phishing website")

print("\nSaved file:", output_path)
