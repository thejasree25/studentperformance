from flask import Flask, render_template, request, redirect, session
import pandas as pd
import joblib
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
import os
from dotenv import load_dotenv

# LOAD ENV VARIABLES
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "supersecretkey")

# DB CONNECTION
def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

# LOAD MODEL
model = joblib.load("model.pkl")

# HOME
@app.route("/")
def home():
    return render_template("home.html")


# REGISTER
@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (username,email,password) VALUES (%s,%s,%s)",
            (
                request.form["username"],
                request.form["email"],
                generate_password_hash(request.form["password"])
            )
        )
        conn.commit()
        conn.close()
        return redirect("/login")

    return render_template("register.html")


# LOGIN
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM users WHERE email=%s",
                       (request.form["email"],))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user["password"], request.form["password"]):
            session["user"] = user["username"]
            session["email"] = user["email"]
            return redirect("/dashboard")

        return "Invalid Login"

    return render_template("login.html")


# DASHBOARD
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM students WHERE result=1")
    passed = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM students WHERE result=0")
    failed = cursor.fetchone()[0]

    conn.close()

    return render_template("dashboard.html",
        total=total,
        passed=passed,
        failed=failed,
        prediction=session.get("prediction"),
        insights=session.get("insights"),
        form_data=session.get("form_data")
    )


# PREDICT
@app.route("/predict", methods=["POST"])
def predict():
    if "user" not in session:
        return redirect("/login")

    data = request.form

    def get_float(key):
        try:
            return float(data.get(key, 0))
        except:
            return 0

    def get_int(key):
        try:
            return int(data.get(key, 0))
        except:
            return 0

    df = pd.DataFrame([{
        "study_hours": get_float("study_hours"),
        "attendance": get_float("attendance"),
        "sleep_hours": get_float("sleep_hours"),
        "assignments": get_float("assignments"),
        "previous_gpa": get_float("previous_gpa"),
        "internet_access": get_int("internet_access"),
        "extracurricular": get_int("extracurricular"),
        "family_income": get_float("family_income"),
        "parental_education": get_int("parental_education"),
        "health_status": get_int("health_status"),
        "travel_time": get_float("travel_time"),
        "study_environment": get_int("study_environment"),
        "motivation_level": get_int("motivation_level")
    }])

    prediction = int(model.predict(df)[0])

    # INSIGHTS
    insights = []

    if df["study_hours"][0] < 2:
        insights.append("Increase study hours")
    if df["attendance"][0] < 75:
        insights.append("Improve attendance")
    if df["sleep_hours"][0] < 6:
        insights.append("Sleep more")
    if df["assignments"][0] < 60:
        insights.append("Complete assignments")

    if not insights:
        insights.append("Excellent performance!")

    session["prediction"] = prediction
    session["insights"] = insights

    return redirect("/dashboard")


# HISTORY
@app.route("/history")
def history():
    if "user" not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT study_hours, attendance, sleep_hours, result 
        FROM students LIMIT 10
    """)

    data = cursor.fetchall()
    conn.close()

    return render_template("history.html",
                           data=data,
                           empty=(len(data) == 0))


# PROFILE
@app.route("/profile")
def profile():
    if "user" not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT username, email FROM users WHERE email=%s",
                   (session["email"],))
    user = cursor.fetchone()

    conn.close()

    return render_template("profile.html",
                           user=user["username"],
                           email=user["email"])


# UPDATE PROFILE
@app.route("/update_profile", methods=["POST"])
def update_profile():
    if "user" not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE users SET username=%s WHERE email=%s",
        (request.form["username"], session["email"])
    )

    conn.commit()
    conn.close()

    session["user"] = request.form["username"]

    return redirect("/profile")


# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# RUN (IMPORTANT FOR RENDER)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))