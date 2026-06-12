from app.chatbot.predictor import get_response


examples = [
    "I forgot my password",
    "My internet is not working",
    "Printer won't print",
    "Thanks for helping",
    "Bye"
]


for message in examples:
    result = get_response(message)

    print(f"\nUser: {message}")
    print(f"Intent: {result['intent']}")
    print(f"Bot: {result['response']}")