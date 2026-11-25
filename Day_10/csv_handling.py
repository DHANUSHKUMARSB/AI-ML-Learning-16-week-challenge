# Day 10 - CSV Handling

import csv
import os

BASE_DIR = os.path.dirname(__file__)
CSV_FILE = os.path.join(BASE_DIR, "expenses_sample.csv")

rows = [
    {"Type": "Expense", "Category": "Food", "Amount": 500},
    {"Type": "Expense", "Category": "Travel", "Amount": 300},
    {"Type": "Income", "Category": "Salary", "Amount": 30000},
]

# Writing CSV with DictWriter (newline="" avoids blank rows on Windows)
with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
    fieldnames = ["Type", "Category", "Amount"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

# Reading CSV back with DictReader
total_expense = 0
with open(CSV_FILE, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["Type"], "-", row["Category"], "-", row["Amount"])
        if row["Type"] == "Expense":
            total_expense += float(row["Amount"])

print("Total Expense from CSV:", total_expense)
