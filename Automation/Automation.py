import re

with open("input.txt", "r", encoding="utf-8") as file:
    text = file.read()


emails = re.findall(r"[A-Za-z0-9._%+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}", text)

emails = list(dict.fromkeys(emails))

with open("emails.txt", "w", encoding="utf-8") as file:
    for email in emails:
        file.write(email + "\n")

print("Total emails:", len(emails))