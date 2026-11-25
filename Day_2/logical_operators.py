# Day 2 - Logical Operators (and, or, not)

balance = 2500
amount = 600
upi_pin_ok = True
is_account_frozen = False

# and: all conditions must be True
if amount > 0 and amount <= balance and upi_pin_ok:
    print("UPI transfer allowed")
else:
    print("UPI transfer blocked")

# or: at least one condition must be True
payment_mode = "UPI"
if payment_mode == "UPI" or payment_mode == "Card":
    print("Digital payment detected - eligible for cashback")

# not: flips True <-> False
if not is_account_frozen:
    print("Account is active")

# Careful with precedence: `not` > `and` > `or`
has_coupon = False
is_weekend = True
bill = 800

if bill > 500 and (has_coupon or is_weekend):
    print("Discount unlocked!")
