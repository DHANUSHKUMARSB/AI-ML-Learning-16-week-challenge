# Day 7 Practical Task - Week 1 Mini Project + Assessment

transactions = [
    {"category": "food", "amount": 500},
    {"category": "shopping", "amount": 800},
    {"category": "food", "amount": 300},
    {"category": "travel", "amount": 1000},
    {"category": "shopping", "amount": 200},
    {"category": "rent", "amount": 5000},
    {"category": "food", "amount": 150},
]


def analyze_expenses(txns):
    total_expense = sum(t["amount"] for t in txns)
    highest_expense = max(t["amount"] for t in txns)
    count_above_500 = len(list(filter(lambda t: t["amount"] > 500, txns)))

    category_totals = {}
    for txn in txns:
        cat = txn["category"]
        amt = txn["amount"]
        category_totals[cat] = category_totals.get(cat, 0) + amt

    high_spending_categories = {
        cat: amt for cat, amt in category_totals.items() if amt > 1000
    }

    return {
        "total_expense": total_expense,
        "highest_expense": highest_expense,
        "count_above_500": count_above_500,
        "category_totals": category_totals,
        "high_spending_categories": high_spending_categories,
    }


report = analyze_expenses(transactions)

print("\n===== PERSONAL EXPENSE REPORT =====")
for key, value in report.items():
    heading = key.replace("_", " ").title()
    if type(value) == dict:
        print(heading)
        for cat, amt in value.items():
            print(f"  * {cat.title():<10}: ₹{amt}")
    else:
        print(f"{heading}: {value}")
    print("-" * 30)
