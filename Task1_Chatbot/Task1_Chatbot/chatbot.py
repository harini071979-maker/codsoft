
def chatbot():
    print("Bot: Hi! I am your chatbot.")
    print("Bot: Ask me anything. Type 'bye' to exit.")

    while True:
        user = input("\nYou: ").lower()

        if "hello" in user or "hi" in user:
            print("Bot: Hello! How can I help you?")

        elif "how are you" in user:
            print("Bot: I am fine! Thank you.")

        elif "your name" in user:
            print("Bot: I am a Python chatbot.")

        elif "python" in user:
            print("Bot: Python is a popular programming language.")

        elif "what can you do" in user:
            print("Bot: I can answer simple questions.")

        elif "thank" in user:
            print("Bot: You're welcome!")

        elif "bye" in user:
            print("Bot: Goodbye! Have a nice day!")
            break

        else:
            print("Bot: Sorry, I don't know that. Ask me something else.")

chatbot()
