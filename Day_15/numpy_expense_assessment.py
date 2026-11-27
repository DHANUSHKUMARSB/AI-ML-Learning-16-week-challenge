# Day 15 Practical Task - NumPy Expense Matrix Assessment

import numpy as np

# 4 months x 3 categories (Food, Travel, Shopping)
months = ["Aug", "Sep", "Oct", "Nov"]
categories = ["Food", "Travel", "Shopping"]

expenses = np.array([
    [2800, 1200, 1800],
    [3000, 1500, 2000],
    [3500, 1000, 2500],
    [4000, 2000, 1500]
])

print("=== NumPy Personal Finance Assessment ===")
print("Shape:", expenses.shape, "| Dims:", expenses.ndim, "| Total cells:", expenses.size)

# 1. Slicing: last 2 months, Food & Travel only
recent_essentials = expenses[-2:, :2]
print("\nLast 2 months (Food & Travel):\n", recent_essentials)

# 2. Row-wise & column-wise totals with axis
monthly_totals = np.sum(expenses, axis=1)
category_totals = np.sum(expenses, axis=0)
category_avgs = np.mean(expenses, axis=0)

print("\nMonthly Totals :", dict(zip(months, monthly_totals.tolist())))
print("Category Totals:", dict(zip(categories, category_totals.tolist())))
print("Category Avgs  :", {c: round(float(a), 2) for c, a in zip(categories, category_avgs)})

# 3. Best / highest spending month
top_month_idx = np.argmax(monthly_totals)
print(f"\nHighest spending month: {months[top_month_idx]} (₹{monthly_totals[top_month_idx]})")

# 4. Conditional filtering + np.where tagging
high_cells = expenses[expenses >= 2500]
print("Entries >= ₹2500:", high_cells)

# 5. Arithmetic projection (10% inflation next year) & Transpose
projected = np.round(expenses * 1.10, 0).astype(int)
print("\nProjected +10% (Transposed: Categories x Months):\n", projected.T)

# 6. Matrix multiplication: weighted risk score per month
# Weights: Food=0.2, Travel=0.3, Shopping=0.5
weights = np.array([[0.2], [0.3], [0.5]])
weighted_scores = expenses @ weights
print("\nWeighted discretionary score per month:\n", weighted_scores.reshape(1, -1))
