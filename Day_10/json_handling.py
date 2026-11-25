# Day 10 - JSON Handling

import json
import os

BASE_DIR = os.path.dirname(__file__)
JSON_FILE = os.path.join(BASE_DIR, "expenses_sample.json")

data = [
    {"id": 1, "type": "Expense", "category": "Food", "amount": 500},
    {"id": 2, "type": "Income", "category": "Salary", "amount": 30000},
]

# Save Python list/dict as JSON file
with open(JSON_FILE, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

# Load JSON back into Python objects
try:
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        loaded = json.load(f)
    print("Loaded JSON records:", len(loaded))
    for item in loaded:
        print(f"#{item['id']} {item['category']}: ₹{item['amount']}")
except (FileNotFoundError, json.JSONDecodeError) as e:
    print("JSON read error:", e)
