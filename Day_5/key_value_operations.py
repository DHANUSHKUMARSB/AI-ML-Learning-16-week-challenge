# Day 5 - Key-Value Operations

budget_limits = {
    "Food": 5000,
    "Travel": 2500,
    "Shopping": 4000
}

print("Keys  :", list(budget_limits.keys()))
print("Values:", list(budget_limits.values()))
print("Items :", list(budget_limits.items()))

# Checking if a key exists
if "Food" in budget_limits:
    print("Food limit is set to ₹", budget_limits["Food"])

# Merging/updating multiple keys at once
budget_limits.update({"Shopping": 3500, "Entertainment": 1500})
print("After update:", budget_limits)

# setdefault adds key only if it doesn't exist yet
budget_limits.setdefault("Health", 2000)
budget_limits.setdefault("Food", 9999)  # won't overwrite existing Food
print("After setdefault:", budget_limits)
