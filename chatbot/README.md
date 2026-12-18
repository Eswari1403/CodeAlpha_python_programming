# 🤖 TASK 4: Basic Chatbot Using Python

## 📌 Project Description

Basic Chatbot is a simple rule-based conversational program developed using Python.

The chatbot interacts with users through the console by accepting text messages and responding with predefined replies.

It recognizes basic messages such as "hello", "hi", "how are you", and "bye". Based on the user's input, the chatbot provides an appropriate response.

The program continues the conversation until the user types "bye", which terminates the chatbot.

This project demonstrates how Python can be used to build a simple interactive chatbot using conditional statements, functions, and loops.

## 🎯 Project Objectives

- To develop a simple rule-based chatbot using Python.
- To understand how chatbots interact with users.
- To provide predefined responses based on user input.
- To practice conditional statements and functions.
- To create a continuous conversation using loops.
- To understand basic text processing.

## 🛠️ Technologies Used

- **Python 3** – Main programming language.
- **Functions** – Organizes chatbot logic into reusable blocks.
- **If-Elif-Else** – Selects appropriate responses.
- **While Loop** – Maintains continuous conversation.
- **Input/Output** – Accepts user messages and displays chatbot responses.
- **String Methods** – Processes user messages.

## ⚙️ How It Works

1. **Start Chatbot:** Displays a welcome message with instructions.
2. **User Input:** Accepts a message from the user.
3. **Text Processing:** Converts the message into lowercase and removes selected punctuation and surrounding spaces.
4. **Response Generation:** Calls the `get_reply()` function to check the message.
5. **Conditional Checking:** Uses if-elif-else statements to identify the matching message.
6. **Display Response:** Returns and displays the predefined reply.
7. **Exit Condition:** When the user types "bye", the chatbot responds with "Goodbye!" and stops the conversation.

## 📂 Project Structure

```text
Basic-Chatbot/
│
├── chatbot.py
└── README.md
```

## 💬 Sample Conversation

```text
Chatbot: Type 'bye' to exit.

You: hello
Chatbot: Hi!

You: how are you
Chatbot: I'm fine, thanks!

You: what is your name
Chatbot: Sorry, I don't understand that.

You: bye
Chatbot: Goodbye!
```

## ✨ Key Features

- Simple text-based conversation.
- Predefined chatbot responses.
- Recognizes basic greetings.
- Handles user input continuously.
- Converts messages to lowercase.
- Removes selected punctuation from user messages.
- Provides a default response for unknown messages.
- Exits when the user types "bye".

## 📚 Python Concepts Learned

- Functions and Function Calling
- Parameters and Return Statements
- If-Elif-Else Statements
- While Loops
- User Input and Output
- String Methods (`lower()`, `strip()`)
- Conditional Logic
- Basic Rule-Based Chatbot Development

## 🚀 How to Run the Project

**Step 1:** Install Python 3 on your computer.

**Step 2:** Save the Python code as `chatbot.py`.

**Step 3:** Open the terminal in your project folder.

**Step 4:** Execute the following command:

```bash
python chatbot.py
```

**Step 5:** Start chatting by entering messages such as "hello" or "how are you".

**Step 6:** Type "bye" to end the conversation.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in developing a simple rule-based chatbot using Python.

I learned how to organize program logic using functions, process user messages using string methods, and generate responses using conditional statements.

I also understood how loops can maintain continuous interaction between a user and a program.

This project improved my understanding of Python fundamentals and introduced me to the basic working principles of conversational systems.

## 🔮 Future Improvements

- Add more predefined questions and responses.
- Include date and time responses.
- Add more flexible keyword recognition.
- Develop a graphical user interface.

---

**Task:** 04 – Basic Chatbot

**Developed with ❤️ using Python**
