# Day 13 - Arrays and Lists Operations

expenses = [500, 1200, 300, 800, 1500, 450]

# Finding min and max manually (single O(n) pass)
min_val = expenses[0]
max_val = expenses[0]
total = 0

for amt in expenses:
    total += amt
    if amt < min_val:
        min_val = amt
    if amt > max_val:
        max_val = amt

print("Expenses:", expenses)
print(f"Min: ₹{min_val} | Max: ₹{max_val} | Total: ₹{total}")

# Prefix sum array (useful for fast range totals)
prefix = []
running = 0
for amt in expenses:
    running += amt
    prefix.append(running)
print("Prefix sums:", prefix)

# Reversing list in-place using two pointers
left = 0
right = len(expenses) - 1
while left < right:
    expenses[left], expenses[right] = expenses[right], expenses[left]
    left += 1
    right -= 1

print("Reversed in-place:", expenses)
