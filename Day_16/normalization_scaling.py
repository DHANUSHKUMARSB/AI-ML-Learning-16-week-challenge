# Day 16 - Normalization and Standardization (Feature Scaling)

import numpy as np

# Raw monthly spending values (₹)
amounts = np.array([450, 1200, 300, 2500, 800], dtype=float)

# 1. Min-Max Normalization -> scales values into [0, 1]
min_val = np.min(amounts)
max_val = np.max(amounts)
min_max_scaled = (amounts - min_val) / (max_val - min_val)

print("Original      :", amounts)
print("Min-Max [0,1] :", np.round(min_max_scaled, 3))

# 2. Z-Score Standardization -> mean = 0, std = 1
mean_val = np.mean(amounts)
std_val = np.std(amounts)
standardized = (amounts - mean_val) / std_val

print("Standardized  :", np.round(standardized, 3))
print(f"Check mean={np.mean(standardized):.4f}, std={np.std(standardized):.4f}")
