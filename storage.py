
import csv
import os

DATA_FILE = "data/students.csv"

HEADERS = [
    "Name",
    "Roll Number",
    "Course",
    "Semester",
    "Email"
]


def save_student(student):

    os.makedirs("data", exist_ok=True)

    file_exists = os.path.exists(DATA_FILE)

    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=HEADERS
        )

        if not file_exists or os.path.getsize(DATA_FILE) == 0:
            writer.writeheader()

        writer.writerow(student)


def load_students():

    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        return list(reader)
