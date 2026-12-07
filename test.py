from chatbot.chatbot import Chatbot

student = {
    "student_email": "gokulrajc63@gmail.com",
    "student_name": "Gokul Raj C"
}

bot = Chatbot(
    role="student",
    user=student
)

bot.start_chat()