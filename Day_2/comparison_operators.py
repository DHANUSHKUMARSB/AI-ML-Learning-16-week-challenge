# Day 2 - Comparison Operators

budget = 5000
food_spent = 4200
travel_spent = 4200

print("food_spent == travel_spent:", food_spent == travel_spent)
print("food_spent != budget:", food_spent != budget)
print("food_spent < budget:", food_spent < budget)
print("food_spent >= 4200:", food_spent >= 4200)

# Chained comparison (nice Python feature)
txn_amount = 350
if 100 <= txn_amount <= 500:
    print(f"₹{txn_amount} is a medium-sized daily expense")

# String comparison (case-sensitive!)
category = "Food"
print("category == 'food':", category == "food")
print("category.lower() == 'food':", category.lower() == "food")
