
import json

from chatbot.preprocessing import TextPreprocessor


class IntentClassifier:

    def __init__(self):

        self.processor = TextPreprocessor()

        # Load intent data
        with open("chatbot/intents.json", "r") as file:
            self.data = json.load(file)

        self.intents = self.data["intents"]

    def calculate_similarity(self, tokens1, tokens2):

        set1 = set(tokens1)
        set2 = set(tokens2)

        if not set1 or not set2:
            return 0

        intersection = set1.intersection(set2)
        union = set1.union(set2)

        return len(intersection) / len(union)

    def predict_intent(self, message, role):

        user_tokens = self.processor.preprocess(message)

        best_score = 0
        predicted_intent = None

        for intent in self.intents:

            # Check whether intent is allowed for this role
            if role not in intent["roles"]:
                continue

            for pattern in intent["patterns"]:

                pattern_tokens = self.processor.preprocess(pattern)

                score = self.calculate_similarity(
                    user_tokens,
                    pattern_tokens
                )

                if score > best_score:
                    best_score = score
                    predicted_intent = intent["tag"]

        # Minimum confidence threshold
        if best_score < 0.25:
            return {
                "intent": "unknown",
                "confidence": best_score
            }

        return {
            "intent": predicted_intent,
            "confidence": best_score
        }
