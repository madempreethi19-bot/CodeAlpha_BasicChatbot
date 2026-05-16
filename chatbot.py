print("Welcome to Simple Chatbot!")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hi" or user == "hello":
        print("Bot: Hello! How can I help you?")
    
    elif user == "how are you":
        print("Bot: I am fine, thank you!")
    
    elif user == "your name":
        print("Bot: I am a simple chatbot.")
    
    elif user == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break
    
    else:
        print("Bot: Sorry, I don't understand that.")