# Day 16 - Spread: Range, Variance, and Standard Deviation

import numpy as np

# Comparing two users with the same average monthly food spend (~₹1500)
user_a = np.array([1450, 1500, 1520, 1480, 1550])  # consistent
user_b = np.array([500, 2500, 800, 2900, 800])     # volatile

for label, arr in [("User A (Consistent)", user_a), ("User B (Volatile)", user_b)]:
    rng = np.ptp(arr)  # max - min
    var_pop = np.var(arr)              # ddof=0 (population)
    std_pop = np.std(arr)
    std_sample = np.std(arr, ddof=1)   # ddof=1 (sample)

    print(f"--- {label} ---")
    print(f"Mean      : ₹{np.mean(arr):.2f}")
    print(f"Range     : ₹{rng} (min={np.min(arr)}, max={np.max(arr)})")
    print(f"Variance  : {var_pop:.2f}")
    print(f"Std (pop) : ₹{std_pop:.2f}")
    print(f"Std (samp): ₹{std_sample:.2f}\n")
