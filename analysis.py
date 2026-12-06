
def calculate_attendance(records):

    total = len(records)

    if total == 0:
        return 0

    present = sum(
        1 for record in records
        if record["Status"] == "Present"
    )

    return (present / total) * 100


def get_student_summary(roll_number, records):

    student_records = [
        record for record in records
        if record["Roll Number"] == roll_number
    ]

    total = len(student_records)

    if total == 0:
        return {
            "Total Classes": 0,
            "Present": 0,
            "Absent": 0,
            "Percentage": 0
        }

    present = sum(
        1 for record in student_records
        if record["Status"] == "Present"
    )

    absent = sum(
        1 for record in student_records
        if record["Status"] == "Absent"
    )

    percentage = (present / total) * 100

    return {
        "Total Classes": total,
        "Present": present,
        "Absent": absent,
        "Percentage": percentage
    }


def get_defaulters(students, records, threshold=75):

    defaulters = []

    for student in students:

        summary = get_student_summary(
            student["Roll Number"],
            records
        )

        if (
            summary["Total Classes"] > 0
            and summary["Percentage"] < threshold
        ):

            defaulters.append({
                "Name": student["Name"],
                "Roll Number": student["Roll Number"],
                "Attendance": summary["Percentage"]
            })

    return defaulters
