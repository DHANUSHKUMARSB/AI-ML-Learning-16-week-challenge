# Day 8 Practical Task - Modular Expense Utility

from datetime import date, timedelta
import math
import random

from finance_utils import add_gst, format_inr
from finance_utils.tax_calc import split_bill


def generate_mock_expenses(count=5):
    random.seed(10)
    sample_merchants = [
        ("Swiggy", "Food"),
        ("Uber", "Travel"),
        ("Amazon", "Shopping"),
        ("Zomato", "Food"),
        ("Metro", "Travel"),
    ]
    records = []
    start_day = date.today() - timedelta(days=count)

    for i in range(count):
        merchant, cat = random.choice(sample_merchants)
        amt = random.randint(120, 1200)
        records.append({
            "date": (start_day + timedelta(days=i + 1)).strftime("%Y-%m-%d"),
            "merchant": merchant,
            "category": cat,
            "amount": amt,
        })
    return records


txns = generate_mock_expenses(5)
subtotal = math.fsum(t["amount"] for t in txns)
with_tax = add_gst(subtotal, rate=0.05)

print("=== Modular Expense Utility ===")
for t in txns:
    print(f"{t['date']} | {t['merchant']:<8} | {t['category']:<9} | {format_inr(t['amount'])}")

print("-" * 46)
print("Subtotal       :", format_inr(subtotal))
print("With 5% service:", format_inr(with_tax))
print("Split (2 ways) :", format_inr(split_bill(with_tax, 2)))
