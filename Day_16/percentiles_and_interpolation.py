# Day 16 - Percentiles and Interpolation Methods

import numpy as np

# Small dataset where percentile falls between two numbers
expenses = np.array([100, 200, 300, 400, 500, 600])
print("Expenses:", expenses)

# 25th percentile index = 0.25 * (6 - 1) = 1.25 (between index 1 -> 200 and index 2 -> 300)
for method in ["linear", "lower", "higher", "midpoint", "nearest"]:
    val = np.percentile(expenses, 25, method=method)
    print(f"25th percentile ({method:<8}): {val}")

# Common spending percentiles on 12-month data
monthly = np.array([1000, 1100, 1200, 1250, 1300, 1400, 1500, 1600, 1700, 1800, 2000, 8000])
print("\nMonthly 10th, 50th, 90th percentiles:", np.percentile(monthly, [10, 50, 90]))

# np.quantile uses 0.0 - 1.0 instead of 0 - 100
print("Quantile 0.90 (linear):", np.quantile(monthly, 0.90))
