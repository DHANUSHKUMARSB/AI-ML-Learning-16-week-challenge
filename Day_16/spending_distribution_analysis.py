# Day 16 Practical Task - Spending Distribution Analysis

import numpy as np

expenses = np.array([
    1000, 1200, 1100, 1300,
    1500, 1400, 1600, 1250,
    1800, 1700, 2000, 8000
])

print("=== Spending Distribution Analysis ===")
print("Monthly expenses :", expenses)
print("Number of records:", expenses.size)

# Central tendency & spread
mean_exp = np.mean(expenses)
median_exp = np.median(expenses)
std_exp = np.std(expenses)

print(f"\nMean   : ₹{mean_exp:.2f}")
print(f"Median : ₹{median_exp:.2f}")
print(f"Std Dev: ₹{std_exp:.2f}")

# Quartiles & IQR
q1 = np.percentile(expenses, 25)
q2 = np.percentile(expenses, 50)
q3 = np.percentile(expenses, 75)
iqr = q3 - q1

lower_fence = q1 - 1.5 * iqr
upper_fence = q3 + 1.5 * iqr

print(f"\nQ1 (25th): ₹{q1:.2f}")
print(f"Q2 (50th): ₹{q2:.2f}")
print(f"Q3 (75th): ₹{q3:.2f}")
print(f"IQR      : ₹{iqr:.2f}")
print(f"Normal Range: ₹{lower_fence:.2f} to ₹{upper_fence:.2f}")

# Separate normal vs outlier expenses
lower_outliers = expenses[expenses < lower_fence]
upper_outliers = expenses[expenses > upper_fence]
normal_expenses = expenses[(expenses >= lower_fence) & (expenses <= upper_fence)]

print("\nLower outliers :", lower_outliers.tolist())
print("Upper outliers :", upper_outliers.tolist())
print("Normal expenses:", normal_expenses.tolist())
print(f"Mean without outliers: ₹{np.mean(normal_expenses):.2f}")
