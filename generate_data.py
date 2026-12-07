
import csv
import os
import random
from datetime import date, timedelta

# Create data folder
os.makedirs("data", exist_ok=True)

STUDENTS_FILE = "data/students.csv"
ATTENDANCE_FILE = "data/attendance.csv"

# Sample student names
first_names = [
    "Aarav", "Riya", "Ananya", "Rahul", "Priya",
    "Aditya", "Neha", "Karan", "Sneha", "Arjun",
    "Ishita", "Kabir", "Meera", "Vivaan", "Aditi",
    "Rohan", "Kavya", "Yash", "Simran", "Dev"
]

last_names = [
    "Sharma", "Verma", "Singh", "Yadav", "Gupta",
    "Mehta", "Kumar", "Malhotra", "Jain", "Rao"
]

students = []

# Generate 100 students
for i in range(100):

    first = random.choice(first_names)
    last = random.choice(last_names)

    student = {
        "Name": f"{first} {last}",
        "Roll Number": str(101 + i),
        "Course": "B.Tech CSE (AI-ML)",
        "Semester": random.choice(["1", "2"]),
        "Email": f"student{101 + i}@example.com"
    }

    students.append(student)

# Save students
with open(STUDENTS_FILE, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Name",
            "Roll Number",
            "Course",
            "Semester",
            "Email"
        ]
    )

    writer.writeheader()
    writer.writerows(students)

# Generate attendance for the last 30 days
attendance_records = []

for day in range(30):

    attendance_date = (
        date.today() - timedelta(days=day)
    ).isoformat()

    for student in students:

        status = random.choices(
            ["Present", "Absent"],
            weights=[80, 20]
        )[0]

        attendance_records.append({
            "Roll Number": student["Roll Number"],
            "Date": attendance_date,
            "Status": status
        })

# Save attendance
with open(ATTENDANCE_FILE, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["Roll Number", "Date", "Status"]
    )

    writer.writeheader()
    writer.writerows(attendance_records)

print("Sample data generated successfully!")
print("Total Students:", len(students))
print("Total Attendance Records:", len(attendance_records))
