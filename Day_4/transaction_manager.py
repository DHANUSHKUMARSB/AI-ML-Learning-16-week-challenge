# Day 4 Practical Task - Transaction Manager

# Immutable account details
account_info = ("SBI", "Savings", "XXXX4857")

# Mutable list of transaction amounts
transactions = [450, 1200, 300, 800]

print(f"Account: {account_info[0]} ({account_info[1]}) - {account_info[2]}")
print("Initial transactions:", transactions)

# Add new expenses
transactions.append(650)
transactions.insert(1, 250)

# Remove a refunded/cancelled transaction
if 1200 in transactions:
    transactions.remove(1200)

# Undo last transaction
cancelled = transactions.pop()
print("Cancelled last entry:", cancelled)

print("Current transactions:", transactions)
print("Recent 3 transactions:", transactions[-3:])

# Quick summary
total = sum(transactions)
highest = max(transactions)
lowest = min(transactions)

print(f"Count   : {len(transactions)}")
print(f"Total   : ₹{total}")
print(f"Highest : ₹{highest}")
print(f"Lowest  : ₹{lowest}")
