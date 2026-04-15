import mysql.connector
import random

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mysql@1234",
    database="student_ai_pro"
)

cursor = conn.cursor()

for _ in range(120):

    study_hours = random.uniform(1, 6)
    attendance = random.randint(40, 100)
    sleep_hours = random.uniform(4, 9)
    assignments = random.randint(30, 100)
    previous_gpa = random.uniform(3, 9)

    internet_access = random.randint(0, 1)
    extracurricular = random.randint(0, 1)
    family_income = random.randint(15000, 100000)

    parental_education = random.randint(1, 5)
    health_status = random.randint(1, 5)
    travel_time = random.uniform(0.5, 3)
    study_environment = random.randint(1, 5)
    motivation_level = random.randint(1, 5)

    score = study_hours*2 + attendance/20 + assignments/20 + previous_gpa

    result = 1 if score > 10 else 0

    cursor.execute("""
    INSERT INTO students (
        study_hours, attendance, sleep_hours,
        assignments, previous_gpa,
        internet_access, extracurricular, family_income,
        parental_education, health_status, travel_time,
        study_environment, motivation_level, result
    ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, (
        study_hours, attendance, sleep_hours,
        assignments, previous_gpa,
        internet_access, extracurricular, family_income,
        parental_education, health_status, travel_time,
        study_environment, motivation_level, result
    ))

conn.commit()
print("✅ Data Inserted")