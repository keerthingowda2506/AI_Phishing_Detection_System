# PhishGuard AI – AI-Based Phishing Website Detection System

## 1. Project Overview

PhishGuard AI is a machine learning-based web application designed to detect phishing websites by analyzing website URLs.

Phishing websites are created to steal sensitive information such as usernames, passwords, banking details, and personal data. PhishGuard AI helps users identify potentially malicious websites before visiting them.

The system uses a Random Forest machine learning algorithm to classify URLs as either **Legitimate** or **Phishing**. It also provides a user-friendly dashboard where users can scan URLs, view detection results, check phishing risk scores, and access their scan history.

## 2. Project Objectives

- To develop an AI-based phishing website detection system.
- To identify suspicious URLs using machine learning.
- To classify websites as legitimate or phishing.
- To display phishing risk scores for scanned URLs.
- To maintain a history of previously scanned URLs.
- To provide a secure and user-friendly web interface.

## 3. Key Features

- **User Registration and Login:** Allows users to create accounts and securely access the application.
- **Google Login:** Supports Google authentication if OAuth is configured.
- **AI-Based URL Detection:** Uses a trained Random Forest model to analyze website URLs.
- **Phishing Risk Score:** Displays a risk score for scanned URLs.
- **Dashboard:** Displays scanning statistics and detection information.
- **Scan History:** Maintains records of previously scanned URLs.
- **Input Validation:** Handles empty and invalid URL inputs.
- **User Authentication:** Restricts dashboard access to authenticated users.

## 4. Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | HTML, CSS, JavaScript |
| Backend | Flask |
| Machine Learning | Scikit-learn |
| Algorithm | Random Forest Classifier |
| Data Processing | Pandas, NumPy |
| Database | SQLite |
| Authentication | Flask-Login, Authlib (Google OAuth) |
| Model Storage | Joblib |
| Data Visualization | Matplotlib, Seaborn |
| Development Environment | Visual Studio Code |

## 5. Machine Learning Algorithm

This project uses the **Random Forest Classifier** algorithm.

Random Forest is a supervised machine learning algorithm that combines multiple decision trees to make predictions.

The model analyzes extracted URL features to identify suspicious patterns and classify URLs into two categories:

- **Legitimate:** The URL is classified as non-phishing by the model.
- **Phishing:** The URL is classified as potentially malicious by the model.

The trained model is saved as:

`models/phishing_model.pkl`

### Model Performance

The current model evaluation produced the following results:

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 91.47% |
| Phishing Precision | 91.30% |
| Phishing Recall | 90.42% |
| Phishing F1-Score | 90.86% |

*Note: These results are based on the project's current test dataset and may vary if the dataset or training configuration changes.*

## 6. Project Structure

```text
AI_Phishing_Detection_System/
│
├── app.py
├── train_model.py
├── evaluate_model.py
├── prepare_dataset.py
├── inspect_dataset.py
├── test_features.py
├── test_prediction.py
├── requirements.txt
├── .env
│
├── dataset/
│   └── cleaned_phishing_urls.csv
│
├── models/
│   └── phishing_model.pkl
│
├── utils/
│   ├── feature_extraction.py
│   └── prediction.py
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   └── scan_history.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│
└── instance/
    └── database files
```

*The structure above is illustrative. Keep the actual filenames and folders from your project if they differ.*

## 7. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project folder:

```bash
cd AI_Phishing_Detection_System
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create or update the `.env` file with the configuration required by your application.

For example, configure your Flask secret key and Google OAuth credentials if Google Login is enabled.

**Important:** Never upload your real `.env` file, passwords, secret keys, or OAuth credentials to GitHub.

### Step 6: Prepare the Dataset

Make sure the required phishing URL dataset is available in the `dataset/` folder.

If dataset preparation is required, run:

```bash
python prepare_dataset.py
```

### Step 7: Train the Machine Learning Model

```bash
python train_model.py
```

The trained model will be saved in the `models/` folder.

If the trained model is already available, you may not need to train it again.

### Step 8: Run the Application

```bash
python app.py
```

### Step 9: Open the Application

Open your browser and visit:

```text
http://127.0.0.1:5000
```

Register an account or log in to start scanning URLs.

## 8. How to Use the Application

1. Open the PhishGuard AI homepage.
2. Register a new account or log in.
3. Access the dashboard.
4. Enter a website URL in the URL scanner.
5. Click the Scan URL button.
6. View the detection result and phishing risk score.
7. Open Scan History to view previously scanned URLs.
8. Log out after completing your session.

## 9. Model Evaluation

The model is evaluated using the following performance metrics:

- **Accuracy:** Measures the overall percentage of correct predictions.
- **Precision:** Measures how many URLs predicted as phishing were actually phishing.
- **Recall:** Measures how many actual phishing URLs were correctly identified.
- **F1-Score:** Represents the balance between precision and recall.
- **Confusion Matrix:** Displays correct and incorrect predictions.

Evaluation graphs are generated using Matplotlib and Seaborn.

## 10. Security Considerations

- User authentication is required to access protected pages.
- Passwords should be stored using secure password hashing.
- Environment variables should be used for sensitive credentials.
- User input should be validated before processing.
- Suspicious URLs should be analyzed by the scanner rather than opened directly.
- Machine learning predictions are not a guarantee that a website is safe.

## 11. Future Enhancements

- Microsoft account authentication.
- Email notifications for phishing detections.
- SMS-based OTP verification.
- Admin dashboard and user management.
- Real-time phishing threat intelligence integration.
- Cloud deployment.
- Improved model performance using larger and updated datasets.

## 12. Conclusion

PhishGuard AI demonstrates how machine learning can be applied to cybersecurity to identify potentially dangerous websites.

By combining Flask web development with a Random Forest classification model, the system provides URL scanning, phishing risk assessment, user authentication, dashboard statistics, and scan history.

The project aims to improve awareness of phishing threats and help users make safer decisions while browsing the internet.

---

**Project Name:** PhishGuard AI – AI-Based Phishing Website Detection System

**Domain:** Artificial Intelligence and Cybersecurity

**Primary Language:** Python