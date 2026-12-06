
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

        writer = csv.DictWriter(file, fieldnames=HEADERS)

        if not file_exists or os.path.getsize(DATA_FILE) == 0:
            writer.writeheader()

        writer.writerow(student)


def load_students():

    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)
        return list(reader)


def write_students(students):

    os.makedirs("data", exist_ok=True)

    with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(students)


def update_student(old_roll_number, updated_student):

    students = load_students()
    updated = False

    for i, student in enumerate(students):

        if student["Roll Number"] == old_roll_number:

            students[i] = updated_student
            updated = True
            break

    if updated:
        write_students(students)

    return updated


def delete_student(roll_number):

    students = load_students()

    updated_students = [
        student for student in students
        if student["Roll Number"] != roll_number
    ]

    if len(updated_students) == len(students):
        return False

    write_students(updated_students)

    return True
