
class Student:

    def __init__(self, name, roll_number, course, semester, email):

        self.name = name
        self.roll_number = roll_number
        self.course = course
        self.semester = semester
        self.email = email

    def to_dict(self):

        return {
            "Name": self.name,
            "Roll Number": self.roll_number,
            "Course": self.course,
            "Semester": self.semester,
            "Email": self.email
        }


class Attendance:

    def __init__(self, roll_number, date, status):

        self.roll_number = roll_number
        self.date = date
        self.status = status

    def to_dict(self):

        return {
            "Roll Number": self.roll_number,
            "Date": self.date,
            "Status": self.status
        }
