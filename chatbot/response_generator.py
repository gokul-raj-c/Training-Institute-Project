
import json
import random


class ResponseGenerator:

    def __init__(self):

        # Load intent data
        with open("chatbot/intents.json", "r") as file:
            self.data = json.load(file)

        self.intents = self.data["intents"]

    def generate_response(self, predicted_intent, role):

        # Handle unknown intent
        if predicted_intent == "unknown":
            return "Sorry, I didn't understand. Could you rephrase your question?"

        # Find matching intent
        for intent in self.intents:

            if intent["tag"] == predicted_intent:

                # Check role permission
                if role not in intent["roles"]:
                    return "Sorry, you are not authorized to access this information."

                # Select a random response
                response = random.choice(intent["responses"])

                return response

        return "Sorry, I couldn't find a suitable response."
