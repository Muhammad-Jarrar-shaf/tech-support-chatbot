import json
import random
import joblib


# Load trained artifacts
model = joblib.load("app/models/intent_classifier.pkl")
vectorizer = joblib.load("app/models/vectorizer.pkl")


# Load responses
with open("data/intents.json", "r") as file:
    intents = json.load(file)


def get_response(message):
    """
    Predict intent and return a chatbot response.
    """

    # Transform user input
    X = vectorizer.transform([message])

    # Predict intent
    predicted_intent = model.predict(X)[0]

    # Find matching response
    for intent in intents["intents"]:
        if intent["tag"] == predicted_intent:
            response = random.choice(intent["responses"])

            return {
                "intent": predicted_intent,
                "response": response
            }

    # Fallback
    return {
        "intent": "unknown",
        "response": "I'm sorry, I couldn't understand your request."
    }