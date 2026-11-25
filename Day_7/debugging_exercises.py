# Day 7 - Debugging Exercises (Buggy vs Fixed)

# Bug 1: Converting decimal string directly with int()
# Buggy: amt = int("450.50")  -> ValueError
amt = int(float("450.50"))
print("Fix 1 (int from decimal string):", amt)

# Bug 2: ZeroDivisionError when income is 0
income = 0
savings = 0
# Buggy: pct = (savings / income) * 100
pct = (savings / income) * 100 if income > 0 else 0
print("Fix 2 (safe percentage):", pct)

# Bug 3: Modifying a list while looping over it skips items
nums = [100, 600, 700, 200]
# Buggy:
# for n in nums:
#     if n > 500:
#         nums.remove(n)  # skips 700!
nums_fixed = [n for n in nums if n <= 500]
print("Fix 3 (filtered <= 500):", nums_fixed)

# Bug 4: Mutable default argument sharing state across calls
# Buggy: def add_tag(tag, tags=[]):
def add_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags

print("Fix 4:", add_tag("Food"), add_tag("Travel"))
