# Day 16 - Outlier Detection (IQR Method and Z-Score)

import numpy as np

expenses = np.array([
    1000, 1200, 1100, 1300,
    1500, 1400, 1600, 1250,
    1800, 1700, 2000, 8000
])

# 1. IQR Method
q1 = np.percentile(expenses, 25)
q3 = np.percentile(expenses, 75)
iqr = q3 - q1

lower_fence = q1 - 1.5 * iqr
upper_fence = q3 + 1.5 * iqr

iqr_outliers = expenses[(expenses < lower_fence) | (expenses > upper_fence)]
print(f"IQR Fences  : [₹{lower_fence:.2f}, ₹{upper_fence:.2f}]")
print("IQR Outliers:", iqr_outliers)

# 2. Z-Score Method (how many std devs away from mean)
mean = np.mean(expenses)
std = np.std(expenses)
z_scores = (expenses - mean) / std

print("\nZ-scores (rounded):", np.round(z_scores, 2))
z_outliers = expenses[np.abs(z_scores) > 2]
print("Z-score Outliers (|z| > 2):", z_outliers)

# 3. Capping outliers instead of dropping them (Winsorization with np.clip)
capped = np.clip(expenses, lower_fence, upper_fence)
print("\nCapped expenses:", np.round(capped, 1))
