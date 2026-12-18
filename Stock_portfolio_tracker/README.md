# 📈 TASK 2: Stock Portfolio Tracker Using Python

## 📌 Project Description

Stock Portfolio Tracker is a simple Python-based application that helps users calculate the total value of their stock investments using predefined stock prices.

The program allows users to enter stock symbols and quantities, calculates the individual investment value, and displays the total portfolio investment.

It uses a predefined dictionary to store stock prices and provides an option to save the portfolio report in either TXT or CSV format.

This project demonstrates how Python can be used to manage financial data, perform calculations, and automate report generation.

## 🎯 Project Objectives

- To create a simple stock portfolio tracking system.
- To accept stock symbols and quantities from users.
- To calculate individual stock investment values.
- To calculate the total portfolio investment.
- To validate user inputs and handle errors.
- To save portfolio reports in TXT or CSV format.

## 🛠️ Technologies Used

- **Python 3** – Main programming language.
- **Dictionary** – Stores predefined stock prices and user quantities.
- **Functions** – Organizes the program into reusable blocks.
- **CSV Module** – Saves portfolio details in CSV format.
- **File Handling** – Writes reports into text and CSV files.
- **Exception Handling** – Handles invalid quantity inputs.

## ⚙️ How It Works

1. **Stock Price Dictionary:** Stores predefined stock symbols and their prices.
2. **User Input:** Accepts stock symbols and quantities from the user.
3. **Stock Validation:** Checks whether the entered stock symbol is available.
4. **Quantity Validation:** Ensures that the quantity is a valid positive whole number.
5. **Portfolio Calculation:** Calculates the investment value for each stock.
6. **Total Investment:** Adds all individual investment values.
7. **Display Report:** Displays stock details in a formatted table.
8. **Save Report:** Allows users to save the results as a TXT or CSV file.

## 📂 Project Structure

```text
Stock-Portfolio-Tracker/
│
├── stock_tracker.py
├── portfolio.txt
├── portfolio.csv
└── README.md
```

## 💻 Sample Input

```text
Available stocks: AAPL, TSLA, GOOGL, MSFT, AMZN

Stock symbol (or 'done'): AAPL
Quantity of AAPL: 5

Stock symbol (or 'done'): TSLA
Quantity of TSLA: 2

Stock symbol (or 'done'): GOOGL
Quantity of GOOGL: 3

Stock symbol (or 'done'): done
```

## 📤 Sample Output

```text
Stock      Qty   Price     Value
AAPL         5     180       900
TSLA         2     250       500
GOOGL        3     140       420

Total investment: $1,820

Save result? (txt/csv/no): csv

Saved to portfolio.csv
```

## ✨ Key Features

- Predefined stock prices using a dictionary.
- User-friendly stock selection.
- Supports multiple stock entries.
- Automatically combines quantities for repeated stock symbols.
- Validates stock symbols.
- Handles invalid quantity inputs.
- Calculates individual and total investment values.
- Displays results in a formatted table.
- Supports TXT and CSV report generation.

## 📚 Python Concepts Learned

- Dictionary and Dictionary Methods (`get()`)
- Functions and Function Calling
- While Loops and Conditional Statements
- User Input and Output
- Exception Handling (`try-except`)
- List Comprehension
- Basic Arithmetic Operations
- CSV Module
- File Handling (`open()`, `write()`)
- String Formatting (f-strings)

## 🚀 How to Run the Project

**Step 1:** Install Python 3 on your computer.

**Step 2:** Save the Python code as `stock_portfolio_tracker.py`.

**Step 3:** Open the terminal in your project folder.

**Step 4:** Run the following command:

```bash
python stock_portfolio_traker.py
```

**Step 5:** Enter the stock symbols and quantities.

**Step 6:** Type `done` when you finish entering stocks.

**Step 7:** Choose whether to save the report as TXT, CSV, or not save it.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in building a menu-driven Python application using functions and dictionaries.

I learned how to accept and validate user inputs, handle exceptions, perform financial calculations, and generate reports using file handling and the CSV module.

This project improved my problem-solving skills and helped me understand how Python can be applied to simple real-world financial tracking tasks.

## ⚠️ Note

The stock prices used in this project are predefined sample values. They are not connected to live stock market data.

---

**Task:** 02 – Stock Portfolio Tracker

**Developed with ❤️ using Python**
