# Day 1 - Basic Data Types

# int (whole numbers)
salary = 30000
transactions_count = 14
print(salary, type(salary))

# float (decimal numbers)
swiggy_bill = 449.50
tax_rate = 0.18
print(swiggy_bill, type(swiggy_bill))

# str (text)
bank_name = "SBI"
upi_id = "dhanush@oksbi"
print(bank_name, type(bank_name))

# bool (True / False)
has_credit_card = True
is_over_budget = False
print(has_credit_card, type(has_credit_card))

# NoneType (no value yet)
bonus = None
print(bonus, type(bonus))

# Quick check on mixing int and float
total = salary + swiggy_bill
print("Total:", total, "->", type(total))
