import pandas as pd
import mysql.connector
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mysql@1234",
    database="student_ai_pro"
)

df = pd.read_sql("SELECT * FROM students", conn)

df = df.drop(columns=["id", "user_id"])

X = df.drop("result", axis=1)
y = df["result"]

X_train, X_test, y_train, y_test = train_test_split(X, y)

model = RandomForestClassifier(n_estimators=200)
model.fit(X_train, y_train)

joblib.dump(model, "model.pkl")

print("✅ Model trained from DB")