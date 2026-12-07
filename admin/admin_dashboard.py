
from chatbot.chatbot import Chatbot


class AdminDashboard:

    def __init__(self):

        # Initialize Admin chatbot
        self.chatbot = Chatbot(role="admin")

    def display_dashboard(self):

        while True:

            print("\n========================================")
            print("             ADMIN DASHBOARD")
            print("========================================")
            print("1. Student Management")
            print("2. Faculty Management")
            print("3. Course Management")
            print("4. Chatbot Assistant")
            print("5. Logout")
            print("========================================")

            choice = input("Enter Your Choice: ")

            if choice == '1':

                from admin.student_management import StudentManagement

                student = StudentManagement()
                student.student_menu()

            # elif choice == '2':

            #     from admin.faculty_management import FacultyManagement

            #     faculty = FacultyManagement()
            #     faculty.faculty_menu()

            # elif choice == '3':

            #     from admin.course_management import CourseManagement

            #     course = CourseManagement()
            #     course.course_menu()

            elif choice == '4':

                self.chatbot.start_chat()

            elif choice == '5':

                self.chatbot.close()

                print("\nAdmin Logged Out Successfully!")
                break

            else:

                print("\nInvalid Choice! Please Try Again.")
