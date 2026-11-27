# Day 15 - Row-wise and Column-wise Calculations Using axis

import numpy as np

# Rows = Months (Sep, Oct, Nov)
# Cols = Categories (Food, Travel, Shopping)
expenses = np.array([
    [3000, 1500, 2000],
    [3500, 1000, 2500],
    [4000, 2000, 1500]
])

months = ["Sep", "Oct", "Nov"]
categories = ["Food", "Travel", "Shopping"]

print("Expense Matrix:\n", expenses)

# axis=1 -> collapse columns -> 1 result per ROW (monthly total/avg)
monthly_totals = np.sum(expenses, axis=1)
monthly_avgs = np.mean(expenses, axis=1)

print("\n--- Row-wise (axis=1: Monthly) ---")
for m, tot, avg in zip(months, monthly_totals, monthly_avgs):
    print(f"{m}: Total = ₹{tot} | Avg per category = ₹{avg:.2f}")

# axis=0 -> collapse rows -> 1 result per COLUMN (category total/avg)
category_totals = np.sum(expenses, axis=0)
category_avgs = np.mean(expenses, axis=0)
category_max = np.max(expenses, axis=0)

print("\n--- Column-wise (axis=0: Category) ---")
for cat, tot, avg, mx in zip(categories, category_totals, category_avgs, category_max):
    print(f"{cat:<10}: Total = ₹{tot} | Avg = ₹{avg:.2f} | Peak = ₹{mx}")
