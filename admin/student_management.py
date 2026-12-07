from database import Database
import mysql.connector

class StudentManagement:
    def __init__(self):
        self.db=Database()
        self.conn=self.db.conn
        self.cursor=self.db.cursor

    def student_menu(self):
        
        while True:
            print("================================")
            print("       STUDENT MANAGEMENT")
            print("================================")
            print("1. Add Student")
            print("2. View All Students")
            print("3. Search Student")
            print("4. Update Student Details")
            print("5. Delete Student")
            print("6. Back to Admin Dashboard")
            print("================================")

            choice = input("Enter Your Choice: ")

            if choice == '1':
                self.add_student()

            elif choice == '2':
                self.view_students()

            elif choice == '3':
                self.search_student()

            elif choice == '4':
                self.update_student_details()

            elif choice == '5':
                self.delete_student()

            elif choice == '6':
                print("Returning to Admin Dashboard...")
                break

            else:
                print("Invalid Choice! Try Again.")

    def add_student(self):
        print("----Add New Student----")
        student_name=input("Enter Student Name: ")
        age=int(input("Enter Student Age: "))
        gender=input("Enter Student Gender: ")
        dob=input("Enter DOB(YYYY-MM-DD): ")
        student_email=input("Enter Student Email: ")
        phone_no=input("Enter Student Phone Number: ")
        password=input("Enter Password: ")
        highest_qualification=input("Enter Highest Qualification: ")
        course_enrolled=input("Enter Course Enrolled: ")
        course_fees=float(input("Enter Course Fees: "))
        fees_paid=float(input("Enter Fees Paid: "))
        batch_time=input("Enter Batch Time: ")
        admission_date=input("Enter Admission Date(YYYY-MM-DD): ")

        query=""" insert into students 
        (student_name,age,gender,dob,student_email,phone_no,password,highest_qualification,course_enrolled,course_fees,fees_paid,batch_time,admission_date)
        values(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values=(student_name, age, gender,dob ,student_email, phone_no, password, highest_qualification, course_enrolled, course_fees, fees_paid, batch_time , admission_date)

        try:
            self.cursor.execute(query,values)
            self.conn.commit()
            print('User Created\n')
        except mysql.connector.Error as e:
            self.conn.rollback()
            print("MySQL Error:", e)

    def view_students(self):
        print("----Students Details----")
        query=""" select * from students """

        try:
            self.cursor.execute(query)
            students=self.cursor.fetchall()

            if not students:
                print("No Students Found\n")
            else:
                print(f"Total Students: {len(students)}") 
                print()
                for student in students:
                    print(f"Student Name: {student['student_name']}")
                    print(f"Age: {student['age']}")
                    print(f"Gender: {student['gender']}")
                    print(f"Email: {student['student_email']}")
                    print(f"Phone Number: {student['phone_no']}")
                    print(f"Highest Qualification: {student['highest_qualification']}")
                    print(f"Course Enrolled: {student['course_enrolled']}")
                    print(f"Course Fees: {student['course_fees']}")
                    print(f"Fees Paid: {student['fees_paid']}")
                    balance_fees = student['course_fees'] - student['fees_paid']
                    print(f"Pending Fees: Rs. {balance_fees}")
                    print(f"Batch Time: {student['batch_time']}")
                    print(f"Admission Date: {student['admission_date']}")
                    print(f"Status: {student['status']}")
                    print()
        except :
            print("Error")

    def search_student(self):
        email=input("Enter Student Email: ")
        query=""" select * from students where student_email=%s"""
        value=(email,)

        try:
            self.cursor.execute(query,value)
            student=self.cursor.fetchone()

            if not student:
                print("No Students Found\n")
            else:
                print("----Student Details----")
                
                print(f"Student Name: {student['student_name']}")
                print(f"Age: {student['age']}")
                print(f"Gender: {student['gender']}")
                print(f"Email: {student['student_email']}")
                print(f"Phone Number: {student['phone_no']}")                   
                print(f"Highest Qualification: {student['highest_qualification']}")
                print(f"Course Enrolled: {student['course_enrolled']}")
                print(f"Course Fees: {student['course_fees']}")
                print(f"Fees Paid: {student['fees_paid']}")
                balance_fees = student['course_fees'] - student['fees_paid']
                print(f"Pending Fees: Rs. {balance_fees}")
                print(f"Batch Time: {student['batch_time']}")
                print(f"Admission Date: {student['admission_date']}")
                print(f"Status: {student['status']}")
                print()
        except :
            print("Error")

    def update_student_details(self):
        print("----Update Student Details----")

        email=input("Enter Student Email: ")

        query=""" select * from students where student_email=%s """

        try:
            self.cursor.execute(query,(email,))
            student=self.cursor.fetchone()
            if not student:
                print("Enter Valid Email\n")
                return
            
            print("1. Update Student Name")
            print("2. Update Age")
            print("3. Update Gender")
            print("4. Update Phone Number")
            print("5. Update Highest Qualification")
            print("6. Update Course Enrolled")
            print("7. Update Course Fees")
            print("8. Update Fees Paid")
            print("9. Update Batch Time")
            print("10. Update Admission Date")
            print("11. Update Status")

            choice=int(input("Enter Your Choice: "))

            match choice:
                case 1:
                    new_value = input("Enter Student Name: ")
                    column = "student_name"
                case 2:
                    new_value = input("Enter Age: ")
                    column = "age"
                case 3:
                    new_value = input("Enter Gender: ")
                    column = "gender"
                case 4:
                    new_value = input("Enter Phone Number: ")
                    column = "phone_no"
                case 5:
                    new_value = input("Enter Highest Qualification: ")
                    column = "highest_qualification"
                case 6:
                    new_value = input("Enter Course Enrolled: ")
                    column = "course_enrolled"
                case 7:
                    new_value = input("Enter Course Fees: ")
                    column = "course_fees"
                case 8:
                    new_value = input("Enter Fees Paid: ")
                    column = "fees_paid"
                case 9:
                    new_value = input("Enter Batch Time: ")
                    column = "batch_time"    
                case 10:
                    new_value = input("Enter Admission Date(YYYY-MM-DD): ")
                    column = "admission_date"
                case 11:
                    new_value = input("Enter Status: ")
                    column = "status"      
                case _:
                    print("Enter Valid Number\n")   
            query = f""" UPDATE students_list SET {column} = %s WHERE student_email = %s """

            self.cursor.execute(query, (new_value, email))
            self.conn.commit()

            if self.cursor.rowcount > 0:
                print("Student Updated Successfully!\n")
            else:
                print("No Changes Made!\n")           
        except:
            print("Error\n")        

    def delete_student(self):
        print("----Delete Student----")

        email=input("Enter Student Email: ")

        query=""" select * from students where student_email=%s """

        try:
            self.cursor.execute(query,(email,))
            student=self.cursor.fetchone()
            if not student:
                print("Enter Valid Email\n")
                return
            
            query = f""" delete from students_list WHERE student_email = %s """

            self.cursor.execute(query, (email,))
            self.conn.commit()

            if self.cursor.rowcount > 0:
                print("Student Deleted Successfully!\n")
            else:
                print("No Changes Made!\n")           
        except:
            print("Error\n")




        

        
