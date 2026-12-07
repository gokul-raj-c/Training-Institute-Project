
from chatbot.chatbot import Chatbot


class StudentDashboard:

    def __init__(self, student):

        self.student = student

        # Initialize Student chatbot
        self.chatbot = Chatbot(
            role="student",
            user=self.student
        )

    def display_dashboard(self):

        while True:

            print("\n========================================")
            print("             STUDENT DASHBOARD")
            print("========================================")

            print(f"Welcome, {self.student['student_name']}!")

            print("1. View Profile")
            print("2. View Course Details")
            print("3. View Faculty Details")
            print("4. View Attendance")
            print("5. View Results")
            print("6. Chatbot Assistant")
            print("7. Logout")

            print("========================================")

            choice = input("Enter Your Choice: ")

            if choice == '1':

                from student.profile import StudentProfile

                profile = StudentProfile(self.student)
                profile.view_profile()

            elif choice == '2':

                print("\nCourse Details Module - Coming Soon")

            elif choice == '3':

                print("\nFaculty Details Module - Coming Soon")

            # elif choice == '4':

            #     from student.attendance import StudentAttendance

            #     attendance = StudentAttendance(self.student)
            #     attendance.view_attendance()

            # elif choice == '5':

            #     from student.results import StudentResults

            #     results = StudentResults(self.student)
            #     results.view_results()

            elif choice == '6':

                self.chatbot.start_chat()

            elif choice == '7':

                self.chatbot.close()

                print("\nLogged Out Successfully!")
                break

            else:

                print("\nInvalid Choice! Please Try Again.")
