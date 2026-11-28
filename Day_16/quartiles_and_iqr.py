# Day 16 - Quartiles (Q1, Q2, Q3) and Interquartile Range (IQR)

import numpy as np

expenses = np.array([
    1000, 1200, 1100, 1300,
    1500, 1400, 1600, 1250,
    1800, 1700, 2000, 8000
])

sorted_exp = np.sort(expenses)
print("Sorted:", sorted_exp)

q1 = np.percentile(expenses, 25)
q2 = np.percentile(expenses, 50)
q3 = np.percentile(expenses, 75)
iqr = q3 - q1

print(f"Q1 (25th percentile / Lower Quartile): ₹{q1:.2f}")
print(f"Q2 (50th percentile / Median)        : ₹{q2:.2f}")
print(f"Q3 (75th percentile / Upper Quartile): ₹{q3:.2f}")
print(f"IQR (Q3 - Q1, middle 50% spread)     : ₹{iqr:.2f}")

# Middle 50% of spending falls between Q1 and Q3
mid_50 = expenses[(expenses >= q1) & (expenses <= q3)]
print("Middle 50% expenses:", np.sort(mid_50))
