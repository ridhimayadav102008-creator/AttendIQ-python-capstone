
import csv
import os

ATTENDANCE_FILE = "data/attendance.csv"

HEADERS = [
    "Roll Number",
    "Date",
    "Status"
]


def save_class_attendance(attendance_list, date):

    os.makedirs("data", exist_ok=True)

    existing_records = []

    if os.path.exists(ATTENDANCE_FILE):

        with open(
            ATTENDANCE_FILE,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for record in reader:

                if record["Date"] != date:
                    existing_records.append(record)

    for student in attendance_list:

        existing_records.append({
            "Roll Number": student["Roll Number"],
            "Date": date,
            "Status": student["Status"]
        })

    with open(
        ATTENDANCE_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=HEADERS
        )

        writer.writeheader()
        writer.writerows(existing_records)


def load_attendance():

    if not os.path.exists(ATTENDANCE_FILE):
        return []

    with open(
        ATTENDANCE_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        return list(reader)
