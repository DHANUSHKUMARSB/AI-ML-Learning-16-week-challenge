# Day 15 - Indexing and Slicing

import numpy as np

# 1D indexing and slicing
expenses = np.array([150, 250, 400, 600, 800])
print("First expense :", expenses[0])
print("Last expense  :", expenses[-1])
print("Middle slice  :", expenses[1:4])
print("Every 2nd item:", expenses[::2])

# 2D indexing and slicing (rows = days, cols = Food, Travel, Shopping)
data = np.array([
    [150, 250, 400],
    [300, 500, 600],
    [200, 350, 700]
])
print("\n2D Data:\n", data)

print("\nFirst row (Day 1):", data[0])
print("Second column (Travel):", data[:, 1])
print("2nd row, 3rd col:", data[1, 2])
print("Top-left 2x2 block:\n", data[0:2, 0:2])

# Important: NumPy slices are views, not copies!
slice_view = data[0:2, 0:2]
slice_copy = data[0:2, 0:2].copy()
slice_copy[0, 0] = 999
print("\nOriginal stays unchanged after editing copy:", data[0, 0])
print("View still matches original:", slice_view[0, 0])
