import os
import secrets
from dotenv import load_dotenv
from authlib.integrations.flask_client import OAuth

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)
from werkzeug.security import generate_password_hash, check_password_hash

from utils.prediction import predict_url
from models import db, User, ScanHistory
from sqlalchemy import func

load_dotenv()
app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "development-key-change-before-deployment"
)

os.makedirs("instance", exist_ok=True)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///phishguard.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
# Initialize Google OAuth
oauth = OAuth(app)

# Register Google as an OAuth provider
google = oauth.register(
    name="google",
    client_id=os.environ.get("GOOGLE_CLIENT_ID"),
    client_secret=os.environ.get("GOOGLE_CLIENT_SECRET"),
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={
        "scope": "openid email profile"
    }
)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return {
        "status": "success",
        "message": "AI Phishing Detection System is running!"
    }


@app.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not username or not email or not password:
            flash("All fields are required.")
            return redirect(url_for("register"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters.")
            return redirect(url_for("register"))

        existing_user = User.query.filter(
            (User.username == username) | (User.email == email)
        ).first()

        if existing_user:
            flash("Username or email already registered.")
            return redirect(url_for("register"))

        hashed_password = generate_password_hash(password)

        new_user = User(
            username=username,
            email=email,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful! Please log in.")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.")

    return render_template("login.html")

@app.route("/auth/google")
def google_login():

    redirect_uri = url_for(
        "google_callback",
        _external=True
    )

    return google.authorize_redirect(redirect_uri)

@app.route("/auth/google/callback")
def google_callback():

    try:
        token = google.authorize_access_token()

        user_info = token.get("userinfo")

        if not user_info:
            flash("Unable to retrieve Google account information.")
            return redirect(url_for("login"))

        email = user_info.get("email", "").strip().lower()
        email_verified = user_info.get("email_verified", False)

        if not email or email_verified is not True:
            flash("Please use a Google account with a verified email.")
            return redirect(url_for("login"))

        user = User.query.filter_by(email=email).first()

        if not user:

            username = email.split("@")[0]

            if User.query.filter_by(username=username).first():
                username = username + "_" + secrets.token_hex(4)

            random_password = secrets.token_urlsafe(32)

            new_user = User(
                username=username,
                email=email,
                password=generate_password_hash(random_password)
            )

            db.session.add(new_user)
            db.session.commit()

            user = new_user

        login_user(user)

        flash("Google login successful!")

        return redirect(url_for("dashboard"))

    except Exception:
        db.session.rollback()
        flash("Google login failed. Please try again.")
        return redirect(url_for("login"))

@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.")
    return redirect(url_for("home"))


@app.route("/detect", methods=["GET", "POST"])
@login_required
def detect():

    result = None
    error = None

    if request.method == "POST":

        url = request.form.get("url", "").strip()

        if not url:
            error = "Please enter a website URL."

        elif len(url) > 2048:
            error = "Please enter a shorter URL."

        else:
            try:
                result = predict_url(url)

                new_scan = ScanHistory(
                    url=result["url"],
                    result=result["result"],
                    risk_score=result["risk_score"],
                    user_id=current_user.id
                )

                db.session.add(new_scan)
                db.session.commit()

            except Exception:
                db.session.rollback()
                error = "Unable to analyze or save this URL. Please try again."
                result = None

    return render_template(
        "detect.html",
        result=result,
        error=error
    )


@app.route("/history")
@login_required
def history():

    scans = ScanHistory.query.filter_by(
        user_id=current_user.id
    ).order_by(
        ScanHistory.scanned_at.desc()
    ).all()

    return render_template(
        "history.html",
        scans=scans
    )

@app.route("/dashboard")
@login_required
def dashboard():

    total_scans = ScanHistory.query.filter_by(
        user_id=current_user.id
    ).count()

    phishing_count = ScanHistory.query.filter_by(
        user_id=current_user.id,
        result="Phishing"
    ).count()

    legitimate_count = ScanHistory.query.filter_by(
        user_id=current_user.id,
        result="Legitimate"
    ).count()

    recent_scans = ScanHistory.query.filter_by(
        user_id=current_user.id
    ).order_by(
        ScanHistory.scanned_at.desc()
    ).limit(5).all()

    return render_template(
        "dashboard.html",
        total_scans=total_scans,
        phishing_count=phishing_count,
        legitimate_count=legitimate_count,
        recent_scans=recent_scans
    )

if __name__ == "__main__":
    app.run(debug=True)
