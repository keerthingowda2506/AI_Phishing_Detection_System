
from utils.feature_extraction import extract_features

test_url = "http://login-verify-account123.com"

result = extract_features(test_url)

print("\nURL:")
print(test_url)

print("\nEXTRACTED FEATURES:")

for feature, value in result.items():
    print(f"{feature}: {value}")
