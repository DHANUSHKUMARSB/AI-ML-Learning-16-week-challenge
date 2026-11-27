# Day 15 - Filtering Using Conditions

import numpy as np

data = np.array([150, 250, 400, 600, 800, 1200, 90])

# Boolean mask
high_mask = data > 300
print("Mask (> 300)    :", high_mask)
print("Expenses > 300  :", data[high_mask])

# Multiple conditions (must use & and | with parentheses, not and/or)
mid_range = data[(data >= 200) & (data <= 700)]
extreme = data[(data < 100) | (data >= 1000)]
print("Between 200-700 :", mid_range)
print("Below 100 or >=1000:", extreme)

# Filtering on a 2D array (returns matching 1D values)
matrix = np.array([
    [3000, 1500, 2000],
    [3500, 1000, 2500],
    [4000, 2000, 1500]
])
print("\n2D entries < 2000:", matrix[matrix < 2000])

# np.where(condition, value_if_true, value_if_false)
labels = np.where(data > 500, "High", "Normal")
print("\nExpense tags:", list(zip(data.tolist(), labels.tolist())))

# Cap any expense above 800 at 800
capped = np.where(data > 800, 800, data)
print("Capped at 800:", capped)
