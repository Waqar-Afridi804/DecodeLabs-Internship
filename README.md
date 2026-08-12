# Simple Rule-Based AI Chatbot in Python

A super clean, easy-to-understand Python chatbot designed for beginners and professionals alike. It demonstrates core Python programming concepts like **Control Flow (`if-elif-else`)**, **String Normalization**, and **Infinite Loops (`while True`)**.

---

## 📄 Complete Python Source Code

Here is the entire chatbot code. It is written simply and clearly so anyone can read and understand it in minutes:

```python
# ==============================================================================
# Simple Rule-Based AI Chatbot in Python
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
```

---

## 🔍 Line-by-Line Explanation for Everyone

### Step 1: The Infinite Loop (`while True`)
- `while True:` creates a loop that runs continuously.
- This allows the user to have an ongoing conversation with the chatbot without the program closing after just one message.

### Step 2: Getting and Cleaning Input (`user_input.lower().strip()`)
- `input("You: ")` pauses the program and waits for the user to type something.
- `.lower()` changes uppercase letters to lowercase (`"HELLO"` becomes `"hello"`).
- `.strip()` removes unnecessary spaces at the start and end of the text.

### Step 3: Exit Rule (`break`)
- If the user types `"bye"`, `"exit"`, `"quit"`, or `"goodbye"`, the bot prints a farewell message.
- `break` immediately stops the `while True` loop and terminates the program.

### Step 4: Greeting & Question Handling (`if-elif-else`)
- `if` and `elif` statements check if the user's input matches any predefined rules.
- If a match is found, the bot prints the corresponding response.

### Step 5: Fallback (`else`)
- If the user types something unknown (e.g., `"xyz"`), the `else` block catches it and gently asks the user to try typing `'help'`.

---

## 🏃 How to Run the Program

1. Open your Terminal or Command Prompt.
2. Navigate to the project directory:
   ```bash
   cd "project 1"
   ```
3. Run the script:
   ```bash
   python chatbot.py
   ```

---

## 💬 Example Output

```text
==================================================
        Welcome to PyBot (Rule-Based AI)         
==================================================
You can start chatting now! Type 'bye' to exit.

You: hello
Bot: Hello! How can I assist you today?

You: what is your name
Bot: My name is PyBot! I am a simple rule-based AI chatbot.

You: how are you
Bot: I am doing great, thank you for asking! How are you?

You: bye
Bot: Goodbye! Have a wonderful day!
```
