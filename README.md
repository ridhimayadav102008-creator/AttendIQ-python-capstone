# 🎓 AttendIQ – Smart Student Attendance Management System

AttendIQ is a Python-based Student Attendance Management System developed as a Python Capstone Project. It provides a simple and user-friendly interface to manage student registration, record daily attendance, monitor attendance percentages, and identify students with low attendance.

The application is built using Python and Streamlit, with CSV files for data storage and Matplotlib for data visualization.

---

## 🏫 College Information

- **University:** K.R. Mangalam University
- **Location:** Gurugram, Haryana, India
- **Department:** Computer Science and Engineering
- **Specialization:** Artificial Intelligence and Machine Learning
- **Program:** B.Tech CSE (AI-ML)

---

## 👥 Team Information

| S. No. | Team Member Name | Student ID |
|---|---|---|
| 1 | Ridhima Yadav | 2601730243 |
| 2 | Sakshi Saraswat | 2601730279 |
| 3 | Shankar Gupta | 2601730190 |
| 4 | Anjali Sharma | 2601730237 |
---

## 👩‍🏫 Faculty Information

- **Faculty Guide:** Ms. Lucky Verma
- **Department:** Computer Science and Engineering
- **University:** K.R. Mangalam University

---

## 📌 Project Details

- **Project Name:** AttendIQ
- **Project Type:** Python Capstone Project
- **Domain:** Student Attendance Management System
- **Programming Language:** Python
- **Academic Program:** B.Tech CSE (AI-ML)

---

## ✨ Features

### 1. Dashboard
- Displays total registered students.
- Shows total attendance entries.
- Displays average attendance percentage.
- Shows the number of defaulters.
- Displays recent attendance activity.
- Visualizes attendance distribution using a pie chart.

### 2. Student Registration
- Register new students.
- Collect student details such as name, roll number, course, semester, and email.
- Prevent duplicate roll number registration.

### 3. Student Records
- View all registered students.
- Display individual student information.
- Show the total number of registered students.

### 4. Mark Attendance
- Select an attendance date.
- Mark students as Present or Absent.
- Save class attendance records.

### 5. Attendance Reports
- View total attendance entries.
- Calculate present and absent counts.
- Calculate overall attendance percentage.
- Display student-wise attendance summaries.
- View total classes, present classes, and absent classes.
- Search attendance using roll number.
- Filter attendance by status and date.
- Download attendance reports in CSV format.

### 6. Defaulter List
- Identify students with attendance below 75%.
- Display student names, roll numbers, and attendance percentages.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive web interface |
| Matplotlib | Data visualization |
| CSV | Student and attendance data storage |
| VS Code | Code editor |
| Git & GitHub | Version control and project hosting |

---

## 📂 Project Structure

```text
AttendIQ/
│
├── main.py
├── models.py
├── storage.py
├── attendance.py
├── analysis.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── students.csv
│   └── attendance.csv
│
└── venv/
```

---

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/ridhimayadav102008-creator/AttendIQ-python-capstone.git
```

### Step 2: Open the Project Folder

```bash
cd AttendIQ
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python -m streamlit run main.py
```

The application will open in your default browser. You can also access it using the local URL displayed in the terminal.

---

## 📊 Attendance Calculation

Attendance percentage is calculated using the following formula:

**Attendance Percentage = (Present Classes / Total Classes) × 100**

Students with attendance below 75% are included in the Defaulter List.

---

## 💾 Data Storage

AttendIQ uses CSV files to store application data:

- `students.csv` stores registered student details.
- `attendance.csv` stores daily attendance records.

This allows the application to retain records between sessions.

---

## 🎯 Project Objective

The main objective of AttendIQ is to simplify student attendance management through a user-friendly digital system. It reduces manual record-keeping and provides useful attendance summaries and performance insights.

---

## 🚀 Future Improvements

- Monthly attendance analytics.
- Advanced attendance visualizations.
- Student and faculty login system.
- Database integration.
- Automated attendance notifications.
- PDF report generation.

---

## 👩‍💻 Developed By

**AttendIQ Project Team**

B.Tech CSE (AI-ML)  
K.R. Mangalam University  
Gurugram, Haryana, India

**Faculty Guide:** Ms. Lucky Verma

---

*AttendIQ – Making Attendance Management Simpler.*
