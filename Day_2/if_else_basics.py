# Day 2 - if / else Basics

account_balance = 1200
order_amount = 450

if order_amount <= account_balance:
    account_balance -= order_amount
    print(f"Payment of ₹{order_amount} successful!")
    print(f"Updated balance: ₹{account_balance}")
else:
    print("Insufficient balance for this transaction.")

# Checking if spending crossed daily limit
daily_limit = 1000
spent_today = 1150

if spent_today > daily_limit:
    extra = spent_today - daily_limit
    print(f"Alert: You exceeded daily limit by ₹{extra}")
else:
    print("Spending is within your daily limit.")
