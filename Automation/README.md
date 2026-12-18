# 📧 TASK 3: Email Extractor – Task Automation Using Python

## 📌 Project Description

Email Extractor is a Python-based task automation project designed to automatically identify and collect email addresses from a text file.

The program reads text from an input file, uses Regular Expressions (RegEx) to find email addresses, removes duplicate entries, and saves all unique email addresses into a separate output file.

This project demonstrates how Python scripts can simplify repetitive tasks and reduce manual effort through automation.

## 🎯 Objective

The main objective of this project is to automate the process of extracting email addresses from text files.

- Automatically identify email addresses.
- Extract valid email patterns using Regular Expressions.
- Remove duplicate email addresses.
- Save extracted emails into a separate file.
- Reduce manual effort and save time.

## 🛠️ Technologies Used

- **Python 3** – Main programming language.
- **re Module** – Identifies email addresses using pattern matching.
- **File Handling** – Reads input data and writes extracted results.
- **Lists & Dictionaries** – Store email addresses and remove duplicates.

## ⚙️ Working Process

1. **Read Input File:** Opens `input.txt` and reads its contents.
2. **Pattern Matching:** Uses `re.findall()` to identify email addresses.
3. **Duplicate Removal:** Uses `dict.fromkeys()` to remove repeated email addresses.
4. **Save Results:** Stores all unique email addresses in `emails.txt`.
5. **Display Results:** Prints the total number of extracted email addresses.

## 📂 Project Structure

```text
Task-3-Email-Extractor/
│
├── input.txt
├── email_extractor.py
├── emails.txt
└── README.md
```

## 💻 Sample Input

**input.txt**

```text
Contact: hello@gmail.com
Support: support@yahoo.com
Personal: hello@gmail.com
Information: info@example.com
```

## 📤 Sample Output

**emails.txt**

```text
hello@gmail.com
support@yahoo.com
info@example.com
```

**Terminal Output**

```text
Total emails: 3
```

## ✨ Key Features

- Automatic email extraction from text files.
- Removes duplicate email addresses.
- Saves extracted emails into a separate file.
- Simple and easy-to-use Python script.
- Reduces repetitive manual work.
- Uses built-in Python modules without external dependencies.

## 🚀 How to Run the Project

**Step 1:** Install Python 3 on your computer.

**Step 2:** Create a file named `input.txt` and add text containing email addresses.

**Step 3:** Save the Python code as `Automation.py`.

**Step 4:** Open the terminal in the project folder.

**Step 5:** Execute the following command:

```bash
python automation.py
```

**Step 6:** Open `emails.txt` to view the extracted email addresses.

## 📚 Key Concepts Learned

- Python Regular Expressions (RegEx).
- File Handling.
- Reading and Writing Text Files.
- `re.findall()` Function.
- Lists and Dictionaries.
- Duplicate Removal.
- Task Automation using Python Scripts.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in automating repetitive tasks using Python. I learned how to extract specific information from text files using Regular Expressions, handle files efficiently, and eliminate duplicate records.

This project improved my understanding of Python scripting and demonstrated how automation can make everyday tasks easier and faster.

---

**Task:** 03 – Task Automation with Python Scripts

**Developed using ❤️ Python**
