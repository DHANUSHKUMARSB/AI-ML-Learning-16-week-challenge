# Day 5 - Dictionary Iteration

transactions = [
    {"merchant": "Swiggy", "amount": 450, "category": "Food"},
    {"merchant": "Uber", "amount": 250, "category": "Travel"},
    {"merchant": "Zomato", "amount": 300, "category": "Food"},
    {"merchant": "Amazon", "amount": 1200, "category": "Shopping"},
    {"merchant": "Rapido", "amount": 150, "category": "Travel"}
]

# Grouping spending by category
category_totals = {}

for t in transactions:
    cat = t["category"]
    amt = t["amount"]
    if cat in category_totals:
        category_totals[cat] += amt
    else:
        category_totals[cat] = amt

# Iterating over keys and values
print("Category Totals:")
for category, total in category_totals.items():
    print(f"- {category}: ₹{total}")

# Iterating only keys
print("\nCategories present:")
for cat in category_totals:
    print("*", cat)
