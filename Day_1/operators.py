# Day 1 - Operators

income = 30000
rent = 8000
food = 4500
travel = 1800

# Arithmetic operators
total_spent = rent + food + travel
leftover = income - total_spent
daily_food_avg = food / 30
whole_days = 1000 // 350        # floor division
remainder_cash = 1000 % 350     # modulo
compound_val = 1000 * (1.08 ** 2)  # exponentiation

print("Total spent:", total_spent)
print("Leftover:", leftover)
print("Daily food avg:", round(daily_food_avg, 2))
print("Whole days:", whole_days, "Remainder:", remainder_cash)
print("2-year 8% growth on 1000:", round(compound_val, 2))

# Assignment operators
wallet = 1000
wallet += 500   # added cash
wallet -= 240   # metro card recharge
wallet *= 2
print("Wallet after updates:", wallet)

# Simple comparison check (gives bool)
print("Spent more than half income?", total_spent > (income / 2))
print("Is food equal to travel?", food == travel)
