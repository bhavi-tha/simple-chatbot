print("🤖 Chatbot: Hello! I am your simple chatbot.")
print("Type 'bye' to end the chat.\n")

while True:
    user = input("You: ").lower()

    if "hello" in user or "hi" in user:
        print("🤖 Chatbot: Hello! How can I help you today?")

    elif "how are you" in user:
        print("🤖 Chatbot: I'm doing great! Thanks for asking.")

    elif "your name" in user:
        print("🤖 Chatbot: I'm a simple Python chatbot created by you!")

    elif "bye" in user:
        print("🤖 Chatbot: Goodbye! Have a great day.")
        break

    else:
        print("🤖 Chatbot: Sorry, I didn't understand that.")
