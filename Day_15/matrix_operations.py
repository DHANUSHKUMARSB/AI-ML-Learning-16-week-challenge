# Day 15 - Matrix Operations

import numpy as np

A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

# Element-wise multiplication vs true matrix multiplication
print("Element-wise (A * B):\n", A * B)
print("Matrix product (A @ B):\n", A @ B)
print("Same via np.dot:\n", np.dot(A, B))

# Identity matrix check
I = np.eye(2, dtype=int)
print("A @ Identity:\n", A @ I)

# Practical example: 2 months x 3 categories (Food, Travel, Shopping)
# Multiplied by category tax/reward weights
quantities = np.array([
    [10, 4, 2],   # Month 1 counts
    [12, 6, 3]    # Month 2 counts
])
unit_costs = np.array([
    [250],   # Food avg
    [180],   # Travel avg
    [900]    # Shopping avg
])

monthly_spend = quantities @ unit_costs
print("\nEstimated spend per month (2x3 @ 3x1):\n", monthly_spend)
