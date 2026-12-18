def get_reply(message):
    if message in ("hello", "hi"):
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."

def chatbot():
    print("Chatbot: Type 'bye' to exit.")
    while True:
        message = input("You: ").lower().strip(" ?!.")
        print("Chatbot:", get_reply(message))
        if message == "bye":
            break

chatbot()