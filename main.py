
from authentication.login import Login


class StudentManagementSystem:

    def __init__(self):
        self.login = Login()

    def main_menu(self):

        while True:

            print("\n========================================")
            print("       STUDENT MANAGEMENT SYSTEM")
            print("========================================")
            print("1. Admin Login")
            print("2. Student Login")
            print("3. Exit")
            print("========================================")

            choice = input("Enter your choice: ")

            if choice == '1':
                self.admin_login()

            elif choice == '2':
                self.student_login()

            elif choice == '3':
                print("\nThank you for using Student Management System!")
                break

            else:
                print("\nInvalid Choice! Please try again.")

    def admin_login(self):

        admin = self.login.admin_login()

        if admin:
            from admin.admin_dashboard import AdminDashboard

            dashboard = AdminDashboard()
            dashboard.display_dashboard()

    def student_login(self):

        student = self.login.student_login()

        if student:
            from student.student_dashboard import StudentDashboard

            dashboard = StudentDashboard(student)
            dashboard.display_dashboard()


if __name__ == "__main__":

    system = StudentManagementSystem()
    system.main_menu()
