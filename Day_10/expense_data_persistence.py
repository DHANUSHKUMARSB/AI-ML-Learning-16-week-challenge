# Day 10 Practical Task - Expense Data Persistence (JSON & CSV)

import csv
import json
import os

BASE_DIR = os.path.dirname(__file__)
JSON_FILE = os.path.join(BASE_DIR, "transactions.json")
CSV_FILE = os.path.join(BASE_DIR, "transactions.csv")

sample_transactions = [
    {"id": 1, "type": "Expense", "category": "Food", "amount": 500},
    {"id": 2, "type": "Expense", "category": "Travel", "amount": 300},
    {"id": 3, "type": "Income", "category": "Salary", "amount": 30000},
    {"id": 4, "type": "Expense", "category": "Shopping", "amount": 1200},
]


def save_json(txns, path):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(txns, file, indent=4)


def load_json(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("JSON file not found!")
        return []
    except json.JSONDecodeError:
        print("Invalid JSON format!")
        return []


def export_csv(txns, path):
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["id", "type", "category", "amount"])
        writer.writeheader()
        writer.writerows(txns)


def calculate_summary(txns):
    total_income = 0
    total_expenses = 0

    for tran in txns:
        if tran["type"].lower() == "income":
            total_income += tran["amount"]
        elif tran["type"].lower() == "expense":
            total_expenses += tran["amount"]

    print(f"Total Income  : ₹{total_income}")
    print(f"Total Expenses: ₹{total_expenses}")
    print(f"Net Balance   : ₹{total_income - total_expenses}")


if __name__ == "__main__":
    save_json(sample_transactions, JSON_FILE)
    loaded = load_json(JSON_FILE)
    export_csv(loaded, CSV_FILE)

    print(f"Saved and loaded {len(loaded)} transactions.\n")
    for t in loaded:
        print(f"[{t['id']}] {t['type']:<7} | {t['category']:<10} | ₹{t['amount']}")

    print("\n--- Summary ---")
    calculate_summary(loaded)
