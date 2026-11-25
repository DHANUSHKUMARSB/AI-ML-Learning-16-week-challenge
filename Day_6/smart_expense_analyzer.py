# Day 6 Practical Task - Smart Expense Analyzer

def calculate_total(*amounts):
    return sum(amounts)


def calculate_average(*amounts):
    if len(amounts) == 0:
        return 0
    return sum(amounts) / len(amounts)


def filter_high_expenses(amounts, threshold=500):
    return list(filter(lambda x: x > threshold, amounts))


def apply_discount(amounts, discount_pct=10):
    factor = (100 - discount_pct) / 100
    return list(map(lambda x: round(x * factor, 2), amounts))


def create_transaction(**details):
    return details


expenses = [100, 450, 700, 1200, 250]

print("Expenses          :", expenses)
print("Total             :", calculate_total(*expenses))
print("Average           :", calculate_average(*expenses))
print("High Expenses (>500):", filter_high_expenses(expenses))
print("After 10% Discount:", apply_discount(expenses, discount_pct=10))

transaction = create_transaction(
    merchant="Amazon",
    amount=1200,
    category="Shopping",
    payment_method="UPI"
)
print("Transaction       :", transaction)
