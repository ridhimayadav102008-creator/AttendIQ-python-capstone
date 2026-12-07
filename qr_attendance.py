import csv
import json
import os
import secrets
from datetime import datetime, timedelta

import qrcode

from storage import load_students


ATTENDANCE_FILE = "data/qr_attendance.csv"
SESSION_FILE = "data/qr_sessions.json"

HEADERS = [
    "Roll Number",
    "Date",
    "Status",
    "Session ID"
]


def read_qr_records():

    if not os.path.exists(ATTENDANCE_FILE):
        return []

    with open(
        ATTENDANCE_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        return list(csv.DictReader(file))


def save_qr_records(records):

    os.makedirs("data", exist_ok=True)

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
        writer.writerows(records)


def get_current_session():

    if not os.path.exists(SESSION_FILE):
        return None

    with open(SESSION_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_session(session):

    os.makedirs("data", exist_ok=True)

    with open(SESSION_FILE, "w", encoding="utf-8") as file:
        json.dump(session, file, indent=4)


def create_qr_session(duration_minutes=10):

    old_session = get_current_session()

    if old_session and old_session.get("active"):
        close_qr_session(old_session["session_id"])

    now = datetime.now()

    session = {
        "session_id": secrets.token_urlsafe(24),
        "date": now.strftime("%Y-%m-%d"),
        "created_at": now.isoformat(),
        "expires_at": (
            now + timedelta(minutes=duration_minutes)
        ).isoformat(),
        "active": True
    }

    save_session(session)

    return session


def generate_qr_code(url):

    os.makedirs("data", exist_ok=True)

    qr = qrcode.make(url)

    qr_path = "data/class_attendance_qr.png"

    qr.save(qr_path)

    return qr_path


def verify_student(roll_number, email):

    students = load_students()

    for student in students:

        if (
            student["Roll Number"].strip().lower()
            == roll_number.strip().lower()
            and student["Email"].strip().lower()
            == email.strip().lower()
        ):
            return student

    return None


def mark_qr_attendance(session_id, roll_number, email):

    session = get_current_session()

    if not session:
        return False, "No attendance session found."

    if session["session_id"] != session_id:
        return False, "Invalid QR Code."

    if not session.get("active"):
        return False, "Attendance session is closed."

    expiry = datetime.fromisoformat(session["expires_at"])

    if datetime.now() > expiry:
        close_qr_session(session_id)
        return False, "QR code expired. Attendance session closed."

    student = verify_student(roll_number, email)

    if not student:
        return False, "Student verification failed."

    records = read_qr_records()

    for record in records:

        if (
            record["Roll Number"] == student["Roll Number"]
            and record["Session ID"] == session_id
        ):
            return False, "Attendance already marked."

    records.append({
        "Roll Number": student["Roll Number"],
        "Date": session["date"],
        "Status": "Present",
        "Session ID": session_id
    })

    save_qr_records(records)

    return True, "Attendance marked Present successfully!"


def close_qr_session(session_id):

    session = get_current_session()

    if not session:
        return False, "No session found."

    if session["session_id"] != session_id:
        return False, "Invalid session."

    if not session.get("active"):
        return False, "Session is already closed."

    students = load_students()
    records = read_qr_records()

    marked_rolls = {
        record["Roll Number"]
        for record in records
        if record.get("Session ID") == session_id
    }

    for student in students:

        roll = student["Roll Number"]

        if roll not in marked_rolls:

            records.append({
                "Roll Number": roll,
                "Date": session["date"],
                "Status": "Absent",
                "Session ID": session_id
            })

    save_qr_records(records)

    session["active"] = False
    session["closed_at"] = datetime.now().isoformat()

    save_session(session)

    return True, "Session closed. Remaining students marked Absent."


def get_session_attendance(session_id):

    records = read_qr_records()

    return [
        record for record in records
        if record.get("Session ID") == session_id
    ]


def update_qr_attendance(session_id, roll_number, new_status):

    if new_status not in ["Present", "Absent"]:
        return False

    records = read_qr_records()

    for record in records:

        if (
            record.get("Session ID") == session_id
            and record["Roll Number"] == roll_number
        ):
            record["Status"] = new_status
            save_qr_records(records)
            return True

    return False