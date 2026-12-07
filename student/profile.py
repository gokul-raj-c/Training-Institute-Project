
from database import Database
import mysql.connector


class StudentProfile:

    def __init__(self, student):
        self.student = student
        self.db = Database()
        self.conn = self.db.conn
        self.cursor = self.db.cursor

    def view_profile(self):

        print("\n========== MY PROFILE ==========")

        query = """
            SELECT * FROM students WHERE student_email = %s """

        try:
            self.cursor.execute( query, (self.student['student_email'],))

            student = self.cursor.fetchone()

            if not student:
                print("Student Profile Not Found!")
                return

            pending_fees = student['course_fees'] - student['fees_paid']

            print("\n------- Personal Details -------")
            print(f"Student Name          : {student['student_name']}")
            print(f"Student Email         : {student['student_email']}")
            print(f"Age                   : {student['age']}")
            print(f"Gender                : {student['gender']}")
            print(f"Phone Number          : {student['phone_no']}")
            print(f"Highest Qualification : {student['highest_qualification']}")

            print("\n------- Academic Details -------")
            print(f"Course Enrolled       : {student['course_enrolled']}")
            print(f"Batch Time            : {student['batch_time']}")
            print(f"Admission Date        : {student['admission_date']}")

            print("\n------- Fee Details -------")
            print(f"Course Fees           : Rs. {student['course_fees']}")
            print(f"Fees Paid             : Rs. {student['fees_paid']}")
            print(f"Pending Fees          : Rs. {pending_fees}")

            print("\n------- Account Details -------")
            print(f"Account Status        : {student['status']}")

            print("\n================================")

        except mysql.connector.Error as e:
            print("Database Error:", e)

    def close_connection(self):
        self.db.close_connection()
