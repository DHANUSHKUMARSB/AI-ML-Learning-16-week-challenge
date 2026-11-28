# Day 16 - Mean, Median, and Skewness from Outliers

import numpy as np

# 12 monthly expenses (notice 8000 is an outlier!)
expenses = np.array([1000, 1200, 1100, 1300, 1500, 1400, 1600, 1250, 1800, 1700, 2000, 8000])

mean_val = np.mean(expenses)
median_val = np.median(expenses)

print("Expenses:", expenses)
print(f"Mean  : ₹{mean_val:.2f}")
print(f"Median: ₹{median_val:.2f}")

# Check what happens without the 8000 outlier
without_outlier = expenses[expenses < 5000]
print("\nWithout outlier (8000):")
print(f"Mean  : ₹{np.mean(without_outlier):.2f}")
print(f"Median: ₹{np.median(without_outlier):.2f}")

# Quick takeaway: mean jumped by ~₹550 because of one spike, median barely moved!
# Simple mode check using np.unique with counts
categories = np.array(["Food", "Travel", "Food", "Shopping", "Food", "Travel"])
vals, counts = np.unique(categories, return_counts=True)
most_common = vals[np.argmax(counts)]
print("\nMost frequent category (mode):", most_common)
