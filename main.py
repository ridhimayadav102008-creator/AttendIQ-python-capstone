
import streamlit as st
import matplotlib.pyplot as plt
import csv
import io

from qr_attendance import (
    create_qr_session,
    generate_qr_code,
    mark_qr_attendance,
    get_current_session,
    close_qr_session,
    get_session_attendance,
    update_qr_attendance
)
from storage import save_student, load_students, update_student
from attendance import save_class_attendance, load_attendance


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AttendIQ",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🎓 AttendIQ")
st.sidebar.write("Student Attendance Management System")

qr_session_param = st.query_params.get("session")
page = st.sidebar.selectbox(
    "Navigation",
    [
        "Dashboard",
        "Student Registration",
        "Student Records",
        "Mark Attendance",
        "Attendance Reports",
        "Defaulter List",
        "QR Attendance"
    ],  
    index=6 if qr_session_param else 0
)


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.title("🎓 AttendIQ")
    st.subheader("Smart Student Attendance Management System")

    st.write(
        "Welcome to AttendIQ! "
        "Manage student attendance and view performance analytics."
    )

    st.divider()

    students = load_students()
    records = load_attendance()

    total_students = len(students)
    total_entries = len(records)

    present = sum(
        1 for r in records
        if r["Status"] == "Present"
    )

    absent = sum(
        1 for r in records
        if r["Status"] == "Absent"
    )

    if total_entries > 0:
        average_attendance = (present / total_entries) * 100
    else:
        average_attendance = 0

    defaulter_count = 0

    for student in students:

        student_records = [
            r for r in records
            if r["Roll Number"] == student["Roll Number"]
        ]

        if student_records:

            student_present = sum(
                1 for r in student_records
                if r["Status"] == "Present"
            )

            percentage = (
                student_present / len(student_records)
            ) * 100

            if percentage < 75:
                defaulter_count += 1

    st.header("Dashboard Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", total_students)
    col2.metric("Attendance Entries", total_entries)
    col3.metric("Average Attendance", f"{average_attendance:.2f}%")
    col4.metric("Defaulters", defaulter_count)

    st.divider()

    # RECENT ATTENDANCE

    st.subheader("🕒 Recent Attendance Activity")

    if records:

        recent_records = records[-5:]
        recent_records.reverse()

        for record in recent_records:

            st.write(
                f'Roll Number: {record["Roll Number"]} | '
                f'Date: {record["Date"]} | '
                f'Status: {record["Status"]}'
            )

    else:
        st.info("No attendance activity available.")

    st.divider()

    # PIE CHART

    st.subheader("📊 Attendance Distribution")

    if total_entries > 0:

        fig, ax = plt.subplots()

        ax.pie(
            [present, absent],
            labels=["Present", "Absent"],
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title("Present vs Absent")

        st.pyplot(fig)
        plt.close(fig)

    else:
        st.info("Attendance data is not available yet.")

    st.divider()

    # CLASS STATUS

    
    # STUDENT-WISE BAR CHART

    st.divider()

    st.subheader("📊 Student-wise Attendance Analysis")

    student_names = []
    student_percentages = []

    for student in students:

        student_records = [
            r for r in records
            if r["Roll Number"] == student["Roll Number"]
        ]

        if student_records:

            student_present = sum(
                1 for r in student_records
                if r["Status"] == "Present"
            )

            student_percentage = (
                student_present / len(student_records)
            ) * 100

            student_names.append(student["Name"])
            student_percentages.append(student_percentage)

    
    if student_names:

        # Create horizontal bar chart
        fig, ax = plt.subplots(
            figsize=(12, max(10, len(student_names) * 0.25))
        )

        ax.barh(student_names, student_percentages)

        ax.set_xlabel("Attendance Percentage")
        ax.set_ylabel("Students")
        ax.set_title("Student-wise Attendance")

        ax.set_xlim(0, 100)

        ax.invert_yaxis()

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

    else:

        st.info("No student attendance data available.")

    st.subheader("Overall Class Performance")

    if total_entries > 0:

        if average_attendance >= 75:
            st.success("Class Attendance: Good")
        else:
            st.warning("Class Attendance: Needs Improvement")

    else:
        st.info("Mark attendance to see class performance.")
        st.divider()

# ==========================================
# STUDENT REGISTRATION
# ==========================================

elif page == "Student Registration":

    st.title("📝 Student Registration")

    st.write("Register a new student in AttendIQ.")

    with st.form("student_registration_form"):

        name = st.text_input("Student Name")

        roll_number = st.text_input("Roll Number")

        course = st.text_input("Course")

        semester = st.selectbox(
            "Semester",
            [
                "1",
                "2",
                "3",
                "4",
                "5",
                "6",
                "7",
                "8"
            ]
        )

        email = st.text_input("Email Address")

        submit = st.form_submit_button("Register Student")

    if submit:

        if not all([
            name.strip(),
            roll_number.strip(),
            course.strip(),
            email.strip()
        ]):

            st.warning("Please fill all the fields.")

        elif "@" not in email or "." not in email:

            st.warning("Please enter a valid email address.")

        else:

            students = load_students()

            duplicate = any(
                s["Roll Number"].lower() == roll_number.strip().lower()
                for s in students
            )

            if duplicate:

                st.error("This Roll Number is already registered.")

            else:

                student = {
                    "Name": name.strip(),
                    "Roll Number": roll_number.strip(),
                    "Course": course.strip(),
                    "Semester": semester,
                    "Email": email.strip()
                }

                save_student(student)

                st.success("Student registered successfully!")

                st.subheader("Registration Details")

                st.write("Name:", student["Name"])
                st.write("Roll Number:", student["Roll Number"])
                st.write("Course:", student["Course"])
                st.write("Semester:", student["Semester"])
                st.write("Email:", student["Email"])


# ==========================================
# STUDENT RECORDS
# ==========================================

elif page == "Student Records":

    st.title("Student Records")
    st.write("Search and manage registered student details.")

    students = load_students()

    st.divider()

    search_query = st.text_input(
        "🔍 Search by Name or Roll Number",
        placeholder="Enter student name or roll number..."
    )

    filtered_students = [
        student for student in students
        if search_query.lower() in student["Name"].lower()
        or search_query.lower() in student["Roll Number"].lower()
    ]

    st.subheader(f"Registered Students ({len(filtered_students)})")

    if not filtered_students:

        st.info("No students found.")

    else:

        for student in filtered_students:

            with st.expander(
                f"{student['Name']} | {student['Roll Number']}"
            ):

                st.write(f"**Course:** {student['Course']}")
                st.write(f"**Semester:** {student['Semester']}")
                st.write(f"**Email:** {student['Email']}")

                st.divider()

                st.subheader("Edit Student Details")

                with st.form(
                    key=f"edit_form_{student['Roll Number']}"
                ):

                    new_name = st.text_input(
                        "Student Name",
                        value=student["Name"]
                    )

                    new_roll = st.text_input(
                        "Roll Number",
                        value=student["Roll Number"]
                    )

                    new_course = st.text_input(
                        "Course",
                        value=student["Course"]
                    )

                    new_semester = st.text_input(
                        "Semester",
                        value=student["Semester"]
                    )

                    new_email = st.text_input(
                        "Email",
                        value=student["Email"]
                    )

                    update_button = st.form_submit_button(
                        "💾 Save Changes"
                    )

                    if update_button:

                        if not all([
                            new_name.strip(),
                            new_roll.strip(),
                            new_course.strip(),
                            new_semester.strip(),
                            new_email.strip()
                        ]):

                            st.error("Please fill all fields.")

                        elif any(
                            s["Roll Number"] == new_roll.strip()
                            and s["Roll Number"] != student["Roll Number"]
                            for s in students
                        ):

                            st.error("This Roll Number already exists.")

                        else:

                            updated_student = {
                                "Name": new_name.strip(),
                                "Roll Number": new_roll.strip(),
                                "Course": new_course.strip(),
                                "Semester": new_semester.strip(),
                                "Email": new_email.strip()
                            }

                            success = update_student(
                                student["Roll Number"],
                                updated_student
                            )

                            if success:

                                st.success("Student details updated!")
                                st.rerun()

                            else:

                                st.error("Could not update student.")

# ==========================================
# MARK ATTENDANCE
# ==========================================

elif page == "Mark Attendance":

    st.title("📅 Mark Class Attendance")

    st.write("Mark attendance for all registered students.")

    students = load_students()

    if students:

        attendance_date = st.date_input(
            "Select Attendance Date"
        )

        attendance_list = []

        st.subheader("Student Attendance")

        for student in students:

            st.write(
                f'{student["Name"]} ({student["Roll Number"]})'
            )

            status = st.radio(
                "Attendance Status",
                ["Present", "Absent"],
                key=student["Roll Number"],
                horizontal=True
            )

            attendance_list.append({
                "Roll Number": student["Roll Number"],
                "Status": status
            })

            st.divider()

        if st.button("Save Class Attendance"):

            save_class_attendance(
                attendance_list,
                str(attendance_date)
            )

            st.success("Full class attendance saved successfully!")

    else:

        st.warning("Please register students first.")


# ==========================================
# ATTENDANCE REPORTS
# ==========================================

elif page == "Attendance Reports":

    st.title("📊 Attendance Reports")

    st.write("View attendance summary and student performance.")

    records = load_attendance()
    students = load_students()

    if records:

        # OVERALL SUMMARY

        total = len(records)

        present = sum(
            1 for r in records
            if r["Status"] == "Present"
        )

        absent = sum(
            1 for r in records
            if r["Status"] == "Absent"
        )

        percentage = (present / total) * 100

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Entries", total)
        col2.metric("Present", present)
        col3.metric("Absent", absent)

        st.subheader("Overall Attendance")
        st.metric("Attendance Percentage", f"{percentage:.2f}%")

        st.divider()

        # STUDENT-WISE SUMMARY

        st.subheader("Student-wise Attendance")

        for student in students:

            student_records = [
                r for r in records
                if r["Roll Number"] == student["Roll Number"]
            ]

            if student_records:

                total_classes = len(student_records)

                present_classes = sum(
                    1 for r in student_records
                    if r["Status"] == "Present"
                )

                absent_classes = sum(
                    1 for r in student_records
                    if r["Status"] == "Absent"
                )

                attendance_percentage = (
                    present_classes / total_classes
                ) * 100

                st.write(f'### {student["Name"]}')

                col1, col2, col3, col4 = st.columns(4)

                col1.metric("Total Classes", total_classes)
                col2.metric("Present", present_classes)
                col3.metric("Absent", absent_classes)
                col4.metric("Attendance", f"{attendance_percentage:.2f}%")

                st.progress(attendance_percentage / 100)

                st.divider()

        # SEARCH AND FILTER

        st.subheader("🔍 Search and Filter Attendance")

        search_roll = st.text_input(
            "Search by Student Roll Number",
            key="attendance_search"
        )

        status_filter = st.selectbox(
            "Filter by Attendance Status",
            ["All", "Present", "Absent"],
            key="attendance_status_filter"
        )

        available_dates = sorted(
            set(r["Date"] for r in records),
            reverse=True
        )

        date_filter = st.selectbox(
            "Filter by Attendance Date",
            ["All"] + available_dates,
            key="attendance_date_filter"
        )

        filtered_records = records.copy()

        if search_roll.strip():

            filtered_records = [
                r for r in filtered_records
                if search_roll.strip().lower()
                in r["Roll Number"].lower()
            ]

        if status_filter != "All":

            filtered_records = [
                r for r in filtered_records
                if r["Status"] == status_filter
            ]

        if date_filter != "All":

            filtered_records = [
                r for r in filtered_records
                if r["Date"] == date_filter
            ]

        st.write(f"Matching Records: {len(filtered_records)}")

        for record in filtered_records:

            student_name = "Unknown"

            for student in students:

                if student["Roll Number"] == record["Roll Number"]:
                    student_name = student["Name"]
                    break

            st.write(
                f'Name: {student_name} | '
                f'Roll Number: {record["Roll Number"]} | '
                f'Date: {record["Date"]} | '
                f'Status: {record["Status"]}'
            )

        st.divider()

        # DOWNLOAD REPORT

        st.subheader("📥 Download Attendance Report")

        csv_data = []

        for record in filtered_records:

            student_name = "Unknown"

            for student in students:

                if student["Roll Number"] == record["Roll Number"]:
                    student_name = student["Name"]
                    break

            csv_data.append({
                "Student Name": student_name,
                "Roll Number": record["Roll Number"],
                "Date": record["Date"],
                "Status": record["Status"]
            })

        csv_columns = [
            "Student Name",
            "Roll Number",
            "Date",
            "Status"
        ]

        csv_file = io.StringIO()

        writer = csv.DictWriter(
            csv_file,
            fieldnames=csv_columns
        )

        writer.writeheader()
        writer.writerows(csv_data)

        st.download_button(
            label="⬇️ Download CSV Report",
            data=csv_file.getvalue(),
            file_name="AttendIQ_Attendance_Report.csv",
            mime="text/csv",
            key="attendance_csv_download"
        )

    else:

        st.info("No attendance records available yet.")


# ==========================================
# DEFAULTER LIST
# ==========================================

elif page == "Defaulter List":

    st.title("⚠️ Defaulter List")

    st.write("Students with attendance below 75%.")

    students = load_students()
    records = load_attendance()

    defaulters = []

    for student in students:

        student_records = [
            r for r in records
            if r["Roll Number"] == student["Roll Number"]
        ]

        if student_records:

            total = len(student_records)

            present = sum(
                1 for r in student_records
                if r["Status"] == "Present"
            )

            percentage = (present / total) * 100

            if percentage < 75:

                defaulters.append({
                    "Name": student["Name"],
                    "Roll Number": student["Roll Number"],
                    "Attendance": f"{percentage:.2f}%"
                })

    if defaulters:

        st.error(f"Total Defaulters: {len(defaulters)}")

        for student in defaulters:

            st.warning(
                f'{student["Name"]} | '
                f'{student["Roll Number"]} | '
                f'Attendance: {student["Attendance"]}'
            )

    else:

        st.success(
            "No defaulters found! "
            "All students with recorded attendance have 75% or above."
        )
# ==========================================
# QR ATTENDANCE
# ==========================================

elif page == "QR Attendance":

    student_session_id = st.query_params.get("session")

    # ======================================
    # STUDENT PANEL
    # ======================================

    if student_session_id:

        st.title("📱 Student QR Attendance")

        st.write("Enter your registered details to mark attendance.")

        with st.form("qr_student_form"):

            roll_number = st.text_input("Roll Number")
            email = st.text_input("Registered Email")

            submit_attendance = st.form_submit_button(
                "Submit Attendance"
            )

        if submit_attendance:

            if not roll_number.strip() or not email.strip():

                st.warning("Please enter both details.")

            else:

                success, message = mark_qr_attendance(
                    student_session_id,
                    roll_number,
                    email
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)

    # ======================================
    # TEACHER PANEL
    # ======================================

    else:

        st.title("📱 QR Attendance Management")

        st.subheader("Teacher Panel")

        session = get_current_session()

        if session and session.get("active"):

            from datetime import datetime

            expiry = datetime.fromisoformat(
                session["expires_at"]
            )

            if datetime.now() > expiry:

                close_qr_session(session["session_id"])
                st.warning("Session expired. Remaining students marked Absent.")

                st.rerun()

        session = get_current_session()

        # START SESSION

        st.subheader("1. Start Attendance Session")

        duration = st.selectbox(
            "QR Validity",
            [5, 10, 15, 20, 30],
            index=1,
            format_func=lambda x: f"{x} minutes"
        )

        if st.button("Generate Class QR Code"):

            if session and session.get("active"):

                st.warning("Please close the current session first.")

            else:

                session = create_qr_session(duration)

                # For local testing only
                qr_url = (
                    f"http://localhost:8501/"
                    f"?session={session['session_id']}"
                )

                qr_path = generate_qr_code(qr_url)

                st.session_state["qr_url"] = qr_url
                st.session_state["qr_path"] = qr_path

                st.success("Attendance session created!")

        if (
            session
            and session.get("active")
            and "qr_path" in st.session_state
        ):

            st.image(
                st.session_state["qr_path"],
                caption="Scan this QR Code"
            )

            st.code(st.session_state["qr_url"])

            st.info(
                f"Session expires at: {session['expires_at']}"
            )

        # CLOSE SESSION

        st.divider()

        st.subheader("2. Close Attendance Session")

        if session and session.get("active"):

            if st.button("Close Session and Mark Remaining Absent"):

                success, message = close_qr_session(
                    session["session_id"]
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)

                st.rerun()

        elif session:

            st.info("No active session. Last session is closed.")

        else:

            st.info("No attendance session created yet.")

        # VIEW AND EDIT ATTENDANCE

        st.divider()

        st.subheader("3. Attendance Records")

        if session:

            records = get_session_attendance(
                session["session_id"]
            )

            if records:

                st.dataframe(
                    records,
                    use_container_width=True
                )

                st.subheader("Edit Student Attendance")

                roll_options = [
                    record["Roll Number"]
                    for record in records
                ]

                selected_roll = st.selectbox(
                    "Select Roll Number",
                    roll_options
                )

                new_status = st.selectbox(
                    "Change Attendance Status",
                    ["Present", "Absent"]
                )

                if st.button("Update Attendance"):

                    updated = update_qr_attendance(
                        session["session_id"],
                        selected_roll,
                        new_status
                    )

                    if updated:
                        st.success("Attendance updated!")
                        st.rerun()
                    else:
                        st.error("Unable to update attendance.")

            else:

                st.info("No attendance records yet.")

        else:

            st.info("Create a session to view attendance.")
