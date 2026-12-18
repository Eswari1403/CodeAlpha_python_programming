# 🎮 TASK 1: Hangman Game Using Python

## 📌 Project Description

Hangman Game is a simple text-based word guessing game developed using Python.

In this game, the computer randomly selects a word from a predefined list of five words, and the player must guess the word one letter at a time.

The player is allowed a maximum of six incorrect guesses. After each guess, the program displays the correctly guessed letters and the remaining attempts.

The game ends when the player successfully guesses the complete word or runs out of attempts.

This project demonstrates the use of Python fundamentals to develop an interactive console-based game.

## 🎯 Project Objectives

- To develop a simple word guessing game using Python.
- To understand random word selection.
- To practice loops and conditional statements.
- To work with strings and lists.
- To validate user input.
- To improve logical thinking and problem-solving skills.

## 🛠️ Technologies Used

- **Python 3** – Main programming language.
- **Random Module** – Selects a random word from the predefined list.
- **Lists** – Stores available words and guessed letters.
- **While Loop** – Repeats the game until the player wins or loses.
- **Conditional Statements** – Checks whether the guessed letter is correct or incorrect.
- **Strings** – Handles words and user inputs.

## ⚙️ How It Works

1. **Word Selection:** The computer randomly selects one word from a list of five predefined words.
2. **Display Word:** The program displays underscores for letters that have not been guessed.
3. **User Input:** The player enters one letter at a time.
4. **Input Validation:** Checks whether the player entered a single alphabetic character.
5. **Duplicate Check:** Prevents the player from guessing the same letter again.
6. **Correct Guess:** Displays the correctly guessed letter in its position.
7. **Incorrect Guess:** Reduces the remaining attempts by one.
8. **Win or Lose:** The player wins by guessing all letters correctly. Otherwise, the game ends after six incorrect guesses.

## 📂 Project Structure

```text
Hangman-Game/
│
├── hangman.py
└── README.md
```

## 💻 Sample Output

```text
Word: _ _ _ _ _ _
Guesses left: 6

Guess a letter: p
correct!

Word: p _ _ _ _ _
Guesses left: 6

Guess a letter: x
incorrect

Word: p _ _ _ _ _
Guesses left: 5

Guess a letter: y
correct!

Word: p y _ _ _ _
Guesses left: 5

you win! The word was python
```

*Note: The actual word and guessing sequence may vary because the computer selects a random word.*

## ✨ Key Features

- Random word selection.
- Five predefined words.
- Maximum of six incorrect guesses.
- Letter-by-letter guessing.
- Displays correctly guessed letters.
- Tracks remaining attempts.
- Prevents repeated guesses.
- Validates user input.
- Displays win or game-over messages.

## 📚 Python Concepts Learned

- Python Random Module (`random.choice()`)
- Lists
- Strings and String Methods (`lower()`, `isalpha()`)
- While Loops
- For Loops
- If-Else Statements
- User Input (`input()`)
- List Methods (`append()`)
- Length Function (`len()`)
- Built-in Functions (`all()`)

## 🚀 How to Run the Project

**Step 1:** Install Python 3 on your computer.

**Step 2:** Save the Python code as `hangman.py`.

**Step 3:** Open the terminal in your project folder.

**Step 4:** Execute the following command:

```bash
python hangman.py
```

**Step 5:** Start guessing the letters displayed on the screen.

**Step 6:** Try to guess the complete word within six incorrect attempts.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in developing an interactive game using Python.

I learned how to use the random module for selecting words, lists for storing guessed letters, loops for repeating game operations, and conditional statements for checking user guesses.

I also improved my understanding of input validation, string manipulation, and logical problem-solving.

This project helped me strengthen my Python programming fundamentals through practical implementation.

---

**Task:** 01 – Hangman Game

**Developed with ❤️ using Python**
