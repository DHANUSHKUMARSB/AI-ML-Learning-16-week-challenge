# Day 8 - Built-in math Module

import math

bill_total = 1247.35
people = 3
raw_share = bill_total / people

print("Raw share :", raw_share)
print("math.ceil :", math.ceil(raw_share))
print("math.floor:", math.floor(raw_share))
print("math.trunc:", math.trunc(raw_share))

# Accurate float sum with fsum vs normal sum
small_fees = [0.1, 0.2, 0.3, 0.4]
print("math.fsum :", math.fsum(small_fees))

# Simple compound growth calculation using math.pow
principal = 10000
rate = 0.07
years = 3
final_amt = principal * math.pow(1 + rate, years)
print(f"FD value after {years} yrs: ₹{final_amt:.2f}")
