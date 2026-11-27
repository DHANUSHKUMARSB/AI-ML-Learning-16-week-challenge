# Day 15 - Arithmetic and Statistical Operations

import numpy as np

expenses = np.array([150, 250, 400, 600, 800])
cashback = np.array([10, 0, 25, 30, 50])

# Vectorized arithmetic (no loops needed)
net_spent = expenses - cashback
with_10pct_hike = expenses * 1.10
print("Expenses        :", expenses)
print("After cashback  :", net_spent)
print("With 10% hike   :", with_10pct_hike)

# Core stats
print("\nTotal expenses  :", np.sum(expenses))
print("Mean / Average  :", np.mean(expenses))
print("Median          :", np.median(expenses))
print("Std deviation   :", round(np.std(expenses), 2))
print("Lowest expense  :", np.min(expenses))
print("Highest expense :", np.max(expenses))

# Index of min and max
print("Index of min    :", np.argmin(expenses))
print("Index of max    :", np.argmax(expenses))

# Cumulative spending over the week
print("Cumulative sum  :", np.cumsum(expenses))
