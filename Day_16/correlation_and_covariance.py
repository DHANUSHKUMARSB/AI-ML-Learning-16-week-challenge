# Day 16 - Correlation and Covariance

import numpy as np

# 6 months of Food orders count vs total Food spend (₹)
order_counts = np.array([8, 12, 15, 10, 18, 20])
food_spend = np.array([2200, 3400, 4100, 2800, 5000, 5600])

# Random unrelated series (e.g. fixed monthly rent)
rent = np.array([8500, 8500, 8500, 8500, 8500, 8500])

# Covariance matrix
cov_matrix = np.cov(order_counts, food_spend)
print("Covariance matrix:\n", np.round(cov_matrix, 2))

# Pearson correlation coefficient (-1 to +1)
corr_matrix = np.corrcoef(order_counts, food_spend)
r = corr_matrix[0, 1]
print(f"\nCorrelation (orders vs food spend): {r:.4f}")

# Negative correlation example: savings vs discretionary spend
discretionary = np.array([2000, 4000, 6000, 8000, 10000])
savings = np.array([18000, 15500, 13000, 11500, 9000])
r_neg = np.corrcoef(discretionary, savings)[0, 1]
print(f"Correlation (discretionary vs savings): {r_neg:.4f}")
