# Day 1 - Type Conversion (Casting)

# String to int and float
raw_income = "35000"
raw_expense = "450.75"

income = int(raw_income)
expense = float(raw_expense)

print("Income:", income, type(income))
print("Expense:", expense, type(expense))

# Note: int("450.75") gives ValueError, so convert to float first then int
rounded_expense = int(float(raw_expense))
print("Truncated expense:", rounded_expense)

# Number to string (needed when concatenating with +)
balance = income - expense
message = "Remaining balance: ₹" + str(balance)
print(message)

# Boolean conversions (0, "", None -> False; everything else -> True)
print("bool(0):", bool(0))
print("bool(500):", bool(500))
print("bool(''):", bool(""))
print("bool('UPI'):", bool("UPI"))
