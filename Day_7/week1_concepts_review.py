# Day 7 - Week 1 Concepts Review

# 1. Variables & formatting
user = "Dhanush"
budget = 10000

# 2. Strings & cleaning
raw_note = "  swiggy , 450 , food  "
parts = [p.strip() for p in raw_note.split(",")]
merchant = parts[0].title()
amt = int(parts[1])
cat = parts[2].title()
print(f"Parsed -> {merchant} | ₹{amt} | {cat}")

# 3. List + Tuple + Dict + Set
account = ("SBI", "Savings")
txns = [
    {"merchant": "Swiggy", "category": "Food", "amount": 450},
    {"merchant": "Uber", "category": "Travel", "amount": 250},
    {"merchant": "Zomato", "category": "Food", "amount": 300},
]
unique_cats = {t["category"] for t in txns}

# 4. Conditionals + Functions
def check_budget(spent, limit=10000):
    if spent > limit:
        return "Over Budget"
    elif spent >= limit * 0.8:
        return "Near Limit"
    return "Safe"

total_spent = sum(t["amount"] for t in txns)
print(f"Account: {account[0]} {account[1]}")
print("Categories:", unique_cats)
print(f"Total: ₹{total_spent} -> Status: {check_budget(total_spent, budget)}")
