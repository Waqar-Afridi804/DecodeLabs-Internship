# ==============================================================================
# Simple Rule-Based AI Chatbot in Python
# ==============================================================================
# This chatbot uses simple control flow (if-elif-else) to respond to predefined
# user inputs. It runs continuously until the user decides to exit.
# ==============================================================================

def start_chatbot():
    print("==================================================")
    print("        Welcome to PyBot (Rule-Based AI)         ")
    print("==================================================")
    print("You can start chatting now! Type 'bye' to exit.\n")

    # Continuous loop: keeps asking for input until the user types exit commands
    while True:
        # 1. Get input from the user
        user_input = input("You: ")

        # 2. Clean the input: convert to lowercase & remove extra spaces
        text = user_input.lower().strip()

        # 3. Handle empty input
        if text == "":
            print("Bot: Please type something so I can respond!\n")
            continue

        # 4. Handle EXIT commands (highest priority)
        if text == "bye" or text == "exit" or text == "quit" or text == "goodbye":
            print("Bot: Goodbye! Have a wonderful day!")
            break  # Stops the while loop and exits the chat

        # 5. Handle GREETING commands
        elif text == "hello" or text == "hi" or text == "hey" or text == "greetings":
            print("Bot: Hello! How can I assist you today?\n")

        # 6. Handle predefined queries
        elif text == "how are you" or text == "how r u":
            print("Bot: I am doing great, thank you for asking! How are you?\n")

        elif text == "what is your name" or text == "who are you":
            print("Bot: My name is PyBot! I am a simple rule-based AI chatbot.\n")

        elif text == "weather":
            print("Bot: I cannot check real-time weather, but I hope it is pleasant today!\n")

        elif text == "help":
            print("Bot: You can say 'hello', ask 'what is your name', ask 'how are you', or type 'bye' to exit.\n")

        # 7. Fallback response for unhandled/unknown inputs
        else:
            print("Bot: Sorry, I don't understand that. Type 'help' to see available commands.\n")


# Entry point to run the chatbot
if __name__ == "__main__":
    start_chatbot()
