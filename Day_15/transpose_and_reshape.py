# Day 15 - Transpose and Reshape

import numpy as np

# 3 months x 3 categories
expenses = np.array([
    [3000, 1500, 2000],
    [3500, 1000, 2500],
    [4000, 2000, 1500]
])

print("Original (3x3):\n", expenses)

# Transpose swaps rows and columns
print("\nTransposed (.T):\n", expenses.T)

# Reshape 3x3 -> 1x9 and 9x1
flat_row = expenses.reshape(1, 9)
col_vec = expenses.reshape(-1, 1)  # -1 lets NumPy figure out the row count
print("\nReshaped (1x9):", flat_row)
print("Reshaped (-1, 1):\n", col_vec)

# Weekly data reshaped into 2 weeks x 4 days
eight_days = np.array([200, 450, 300, 150, 500, 250, 600, 350])
two_weeks = eight_days.reshape(2, 4)
print("\n2 weeks x 4 days:\n", two_weeks)

# flatten() always makes a copy; ravel() returns a view when possible
print("Flattened:", two_weeks.flatten())
