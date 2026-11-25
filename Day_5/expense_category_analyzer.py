# Day 5 Practical Task - Expense Category Analyzer

transactions = [
    {"merchant": "Swiggy", "amount": 450, "category": "Food"},
    {"merchant": "Uber", "amount": 250, "category": "Travel"},
    {"merchant": "Zomato", "amount": 300, "category": "Food"},
    {"merchant": "Amazon", "amount": 1200, "category": "Shopping"},
    {"merchant": "Rapido", "amount": 150, "category": "Travel"},
    {"merchant": "Netflix", "amount": 499, "category": "Entertainment"}
]

# Extract unique categories and merchants
unique_categories = set()
unique_merchants = set()
total_spending = 0
category_spending = {}

for txn in transactions:
    cat = txn["category"]
    amt = txn["amount"]
    unique_categories.add(cat)
    unique_merchants.add(txn["merchant"])
    total_spending += amt

    category_spending[cat] = category_spending.get(cat, 0) + amt

print("Unique Categories:", unique_categories)
print("Total Merchants  :", len(unique_merchants))
print(f"Total Spending   : ₹{total_spending}")

print("\nCategory-wise Spending:")
top_category = ""
top_amount = 0

for cat, amt in category_spending.items():
    pct = (amt / total_spending) * 100
    print(f"{cat:<15} : ₹{amt:>5} ({pct:.1f}%)")
    if amt > top_amount:
        top_amount = amt
        top_category = cat

print(f"\nHighest spending category: {top_category} (₹{top_amount})")
