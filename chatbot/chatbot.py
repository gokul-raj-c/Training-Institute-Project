
from chatbot.intent_classifier import IntentClassifier
from chatbot.response_generator import ResponseGenerator
from database import Database

import mysql.connector


class Chatbot:

    def __init__(self, role, user=None):

        self.role = role
        self.user = user

        # Initialize NLP components
        self.classifier = IntentClassifier()
        self.generator = ResponseGenerator()

        # Database connection (created only when required)
        self.db = None
        self.cursor = None

    # --------------------------------
    # DATABASE CONNECTION
    # --------------------------------

    def connect_database(self):

        if self.db is None:

            self.db = Database()
            self.cursor = self.db.cursor

    # --------------------------------
    # STUDENT DATABASE OPERATIONS
    # --------------------------------

    def get_student_details(self):

        if not self.user or not self.user.get("student_email"):
            return None

        try:

            self.connect_database()

            query = """
                SELECT
                    course_enrolled,
                    course_fees,
                    fees_paid
                FROM students
                WHERE student_email = %s
            """

            self.cursor.execute(
                query,
                (self.user["student_email"],)
            )

            return self.cursor.fetchone()

        except mysql.connector.Error as e:

            print("Database Error:", e)
            return None

    def get_student_response(self, intent):

        student = self.get_student_details()

        if student is None:
            return "Unable to retrieve your student information."

        if intent == "student_course":

            course = student["course_enrolled"]

            if not course:
                return "No course is currently assigned to your account."

            return f"Your enrolled course is {course}."

        elif intent == "student_fees":

            course_fees = student["course_fees"] or 0
            fees_paid = student["fees_paid"] or 0

            pending_fees = course_fees - fees_paid

            return (
                f"Course Fees: Rs. {course_fees:.2f}\n"
                f"Fees Paid: Rs. {fees_paid:.2f}\n"
                f"Pending Fees: Rs. {pending_fees:.2f}"
            )

        return "Sorry, I couldn't retrieve that information."

    # --------------------------------
    # ADMIN DATABASE OPERATIONS
    # --------------------------------

    def get_admin_response(self, intent):

        try:

            self.connect_database()

            if intent == "admin_student_count":

                query = """
                    SELECT COUNT(*) AS total_students
                    FROM students
                """

                self.cursor.execute(query)

                result = self.cursor.fetchone()

                return (
                    f"Total registered students: "
                    f"{result['total_students']}"
                )

            elif intent == "admin_active_students":

                query = """
                    SELECT COUNT(*) AS active_students
                    FROM students
                    WHERE LOWER(status) = 'active'
                """

                self.cursor.execute(query)

                result = self.cursor.fetchone()

                return (
                    f"Total active students: "
                    f"{result['active_students']}"
                )

            elif intent == "admin_inactive_students":

                query = """
                    SELECT COUNT(*) AS inactive_students
                    FROM students
                    WHERE LOWER(status) = 'inactive'
                """

                self.cursor.execute(query)

                result = self.cursor.fetchone()

                return (
                    f"Total inactive students: "
                    f"{result['inactive_students']}"
                )

            return "Sorry, I couldn't retrieve that information."

        except mysql.connector.Error as e:

            print("Database Error:", e)

            return "Unable to retrieve student statistics."

    # --------------------------------
    # MAIN RESPONSE HANDLER
    # --------------------------------

    def get_response(self, message):

        # Predict user intent
        result = self.classifier.predict_intent(
            message,
            self.role
        )

        predicted_intent = result["intent"]

        # Student database responses
        if self.role == "student":

            if predicted_intent in [
                "student_course",
                "student_fees"
            ]:

                return self.get_student_response(
                    predicted_intent
                )

        # Admin database responses
        elif self.role == "admin":

            if predicted_intent in [
                "admin_student_count",
                "admin_active_students",
                "admin_inactive_students"
            ]:

                return self.get_admin_response(
                    predicted_intent
                )

        # Static response for remaining intents
        return self.generator.generate_response(
            predicted_intent,
            self.role
        )

    # --------------------------------
    # CLOSE DATABASE CONNECTION
    # --------------------------------

    def close(self):

        if self.db is not None:

            self.db.close_connection()

            self.db = None
            self.cursor = None

    # --------------------------------
    # CHAT INTERFACE
    # --------------------------------

    def start_chat(self):

        print("\n===================================")
        print("       SYSTEM CHATBOT")
        print("===================================")

        print("Type 'exit' to close the chatbot.")

        try:

            while True:

                message = input("\nYou: ").strip()

                if not message:

                    print("Bot: Please enter a message.")
                    continue

                if message.lower() in ["exit", "quit"]:

                    print("Bot: Goodbye!")
                    break

                response = self.get_response(message)

                print("Bot:", response)

        finally:

            self.close()
