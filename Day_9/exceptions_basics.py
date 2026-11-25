# Day 9 - Exceptions Basics

# 1. ValueError when converting bad text
raw_amt = "four hundred"
try:
    amt = float(raw_amt)
except ValueError:
    print("ValueError caught: could not convert amount to number")

# 2. ZeroDivisionError
total_spent = 1500
days = 0
try:
    avg = total_spent / days
except ZeroDivisionError:
    print("ZeroDivisionError caught: days cannot be 0")

# 3. KeyError and IndexError
txn = {"merchant": "Swiggy", "amount": 450}
items = [100, 200]

try:
    print(txn["category"])
except KeyError as e:
    print(f"KeyError caught: missing key {e}")

try:
    print(items[5])
except IndexError:
    print("IndexError caught: list index out of range")
