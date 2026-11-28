# Day 16 - Normal, Right-Skewed, and Left-Skewed Distributions

import numpy as np

# 1. Normal (symmetric) distribution: mean ~= median
normal_spend = np.array([1100, 1200, 1300, 1400, 1500, 1600, 1700])

# 2. Right-skewed (positive skew): few very high expenses pull mean > median
right_skewed = np.array([1000, 1100, 1200, 1250, 1300, 1400, 8000])

# 3. Left-skewed (negative skew): few very low values pull mean < median
left_skewed = np.array([200, 400, 4500, 4700, 4800, 4900, 5000])


def describe_shape(name, arr):
    mean_v = np.mean(arr)
    median_v = np.median(arr)
    diff = mean_v - median_v

    if abs(diff) < 1e-6:
        shape = "Symmetric (Normal-like: mean == median)"
    elif diff > 0:
        shape = "Right-skewed (mean > median)"
    else:
        shape = "Left-skewed (mean < median)"

    print(f"--- {name} ---")
    print(f"Data  : {arr}")
    print(f"Mean  : ₹{mean_v:.2f} | Median: ₹{median_v:.2f}")
    print(f"Shape : {shape}\n")


describe_shape("Daily Lunch Spend", normal_spend)
describe_shape("Monthly Expenses with Spike", right_skewed)
describe_shape("Monthly Savings Consistency", left_skewed)
