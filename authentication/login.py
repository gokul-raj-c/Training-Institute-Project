from database import Database

class Login:
    def __init__(self):
        self.db = Database()
        self.conn = self.db.conn
        self.cursor = self.db.cursor

    ADMIN_EMAIL = "admin@gmail.com"
    ADMIN_PASSWORD = "admin123"

    def admin_login(self):
        print("--- Admin Login ---")

        email = input("Enter Email: ")
        password = input("Enter Password: ")

        if (email == self.ADMIN_EMAIL and
                password == self.ADMIN_PASSWORD):
            print("Admin Login Successful!\n")
            return True

        else:
            print("Invalid Username or Password!\n")
            return False

    def student_login(self):
        print("--- Admin Login ---")
        
        email = input("Enter Email: ")
        password = input("Enter Password: ")

        query=""" select * from students where student_email = %s and password=%s """

        try:
            self.cursor.execute(query, (email,password,))
            student = self.cursor.fetchone()
            if not student:
                print("Invalid Username or Password!\n")
                return False
            return {
                    'student_email': student['student_email'],
                    'student_name': student['student_name']
                }
        except:
            print("Error")
        