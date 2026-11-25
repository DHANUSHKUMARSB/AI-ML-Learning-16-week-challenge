# Day 1 Practical Task - Personal Finance Calculator

name = input("Enter your name: ")
if len(name.strip()) == 0:
    name = "Dhanush"

monthly_income = float(input("Enter your monthly income: "))
rent_expense = float(input("Enter rent / housing expense: "))
food_expense = float(input("Enter food expense: "))
other_expense = float(input("Enter other expenses: "))

total_expense = rent_expense + food_expense + other_expense
monthly_savings = monthly_income - total_expense

saving_percentage = 0.0
if monthly_income > 0:
    saving_percentage = (monthly_savings / monthly_income) * 100

print("\n===== Personal Finance Summary =====")
print(f"Name           : {name}")
print(f"Monthly Income : ₹{monthly_income:,.2f}")
print(f"Total Expenses : ₹{total_expense:,.2f}")
print(f"Monthly Savings: ₹{monthly_savings:,.2f}")
print(f"Savings Rate   : {saving_percentage:.1f}%")
print(f"Projected Yearly Savings: ₹{monthly_savings * 12:,.2f}")
