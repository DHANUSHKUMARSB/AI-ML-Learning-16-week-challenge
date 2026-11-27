# Day 15 - Array Creation and Properties

import numpy as np

# 1D array from a Python list
daily_expenses = np.array([150, 250, 400, 600, 800])
print("1D expenses:", daily_expenses)

# 2D array (rows = months, cols = Food, Travel, Shopping)
monthly_matrix = np.array([
    [3000, 1500, 2000],
    [3500, 1000, 2500],
    [4000, 2000, 1500]
])
print("\n2D matrix:\n", monthly_matrix)

# Properties
print("\nShape     :", monthly_matrix.shape)
print("Dimensions:", monthly_matrix.ndim)
print("Total size:", monthly_matrix.size)
print("Data type :", monthly_matrix.dtype)

# Handy array creation helpers
empty_budget = np.zeros((2, 3))
default_flags = np.ones(4, dtype=int)
days = np.arange(1, 8)          # days 1 to 7
milestones = np.linspace(0, 10000, 5)  # 5 evenly spaced savings targets

print("\nZeros:\n", empty_budget)
print("Ones :", default_flags)
print("Days :", days)
print("Savings milestones:", milestones)

# Type conversion with astype
float_expenses = daily_expenses.astype(float)
print("As float:", float_expenses, float_expenses.dtype)
