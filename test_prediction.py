
from utils.prediction import predict_url

# Sample URLs for testing
test_urls = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.microsoft.com",
    "http://login-verify-account123.com",
    "http://secure-update-account-example.com"
]

print("\n====================================")
print("       PHISHGUARD AI TESTING")
print("====================================")

for url in test_urls:

    try:
        result = predict_url(url)

        print("\nWebsite URL:", result["url"])
        print("Prediction:", result["result"])
        print("Phishing Risk Score:", result["risk_score"], "%")
        print("------------------------------------")

    except Exception as error:
        print("\nError analyzing:", url)
        print("Error:", error)

print("\nTesting completed!")
