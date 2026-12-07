# 🛡️ PhishGuard AI – AI-Based Phishing Website Detection System

An intelligent web-based phishing detection system that uses Machine Learning to identify suspicious and potentially malicious URLs. PhishGuard AI helps users evaluate website URLs and distinguish between phishing and legitimate websites.

## 📌 Project Overview

Phishing attacks are a common cybersecurity threat in which attackers create fraudulent websites to steal sensitive information such as usernames, passwords, and financial details.

**PhishGuard AI** uses a Machine Learning classification model to analyze URL characteristics and predict whether a website is likely to be phishing or legitimate.

The application provides a user-friendly interface, URL scanning, prediction results, a dashboard, and scan history.

## ✨ Key Features

- **User Authentication:** User registration and login.
- **URL Detection:** Scan URLs to identify potential phishing websites.
- **Machine Learning:** Random Forest classification model.
- **Dashboard:** View scan statistics and detection results.
- **Scan History:** Review previously scanned URLs.
- **Google Login:** Google OAuth authentication, when configured.
- **Performance Evaluation:** Model evaluation using standard classification metrics.

## 🖥️ Application Screenshots

Add screenshots of your running application in the `screenshots` folder.

| Application Page | Screenshot |
|---|---|
| Home Page | `screenshots/home.png` |
| Login Page | `screenshots/login.png` |
| Registration Page | `screenshots/register.png` |
| Dashboard | `screenshots/dashboard.png` |
| URL Detection | `screenshots/detection.png` |
| Scan History | `screenshots/history.png` |

## 🧠 Machine Learning Model

The project uses a **Random Forest Classifier** to classify URLs.

The model analyzes extracted URL features and predicts whether a URL belongs to the phishing or legitimate category.

### Model Performance

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 91.47% |
| Phishing Precision | 91.30% |
| Phishing Recall | 90.42% |
| Phishing F1-Score | 90.86% |

### Confusion Matrix

| | Predicted Legitimate | Predicted Phishing |
|---|---:|---:|
| Actual Legitimate | 1507 | 124 |
| Actual Phishing | 138 | 1302 |

The evaluation results are available in the `evaluation_results` directory.

## 🛠️ Technologies Used

**Frontend**
- HTML5
- CSS3
- JavaScript

**Backend**
- Python
- Flask

**Machine Learning**
- Scikit-learn
- Pandas
- NumPy
- Random Forest

**Database and Authentication**
- SQLAlchemy
- Flask-Login
- Authlib (Google OAuth, when configured)

**Development Tools**
- Visual Studio Code
- Git
- GitHub

## 📂 Project Structure

```text
AI_Phishing_Detection_System/
│
├── app.py
├── models.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── dataset/
│   ├── Mapping_File.xlsx
│   └── cleaned_phishing_urls.csv
│
├── models/
│   └── phishing_model.pkl
│
├── evaluation_results/
│   ├── confusion_matrix.png
│   └── performance_metrics.png
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── detect.html
│   └── history.html
│
├── static/
│   └── css/
│       └── style.css
│
├── utils/
│   ├── feature_extraction.py
│   └── prediction.py
│
├── train_model.py
├── prepare_dataset.py
├── evaluate_model.py
├── inspect_dataset.py
├── test_features.py
└── test_prediction.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/keerthingowda2506/AI_Phishing_Detection_System.git
```

### 2. Navigate to the project directory

```bash
cd AI_Phishing_Detection_System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root and configure the required application secrets and OAuth credentials if your setup uses them.

Do not upload `.env` or private credentials to GitHub.

### 7. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 📊 Model Evaluation

The trained model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

Evaluation graphs are stored in the `evaluation_results` folder.

## 🔮 Future Enhancements

- Microsoft OAuth authentication.
- SMS-based OTP verification.
- Browser extension for real-time URL protection.
- Improved detection using additional machine learning techniques.
- Real-time threat intelligence integration.

## ⚠️ Disclaimer

PhishGuard AI is an educational cybersecurity project. Its predictions are not a guarantee that a website is safe or malicious. Always verify suspicious links and avoid entering sensitive information on untrusted websites.

## 👩‍💻 Author

**Project:** PhishGuard AI – AI-Based Phishing Website Detection System

**GitHub Repository:**  
https://github.com/keerthingowda2506/AI_Phishing_Detection_System

---

⭐ If you find this project interesting, consider giving the repository a star!