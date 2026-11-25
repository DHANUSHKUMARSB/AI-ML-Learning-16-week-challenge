# Day 2 Practical Task - Budget Analyzer

monthly_income = int(input("Enter monthly income: "))
monthly_expenses = int(input("Enter monthly expenses: "))

if monthly_income <= 0:
    print("Invalid income! Income should be greater than 0.")
else:
    monthly_savings = monthly_income - monthly_expenses
    expense_percentage = (monthly_expenses / monthly_income) * 100
    savings_percentage = (monthly_savings / monthly_income) * 100

    if monthly_expenses > monthly_income:
        expense_status = "Overspending"
        savings_status = "No Savings"
    else:
        if expense_percentage <= 50:
            expense_status = "Healthy"
        elif expense_percentage <= 80:
            expense_status = "Moderate"
        else:
            expense_status = "High Expenses"

        if savings_percentage > 40:
            savings_status = "Excellent"
        elif savings_percentage > 30:
            savings_status = "Good"
        elif savings_percentage > 10:
            savings_status = "Average"
        else:
            savings_status = "Needs Improvement"

    print("\n--- Budget Analysis ---")
    print(f"Savings            : ₹{monthly_savings}")
    print(f"Expense Percentage : {expense_percentage:.2f}%")
    print(f"Expense Status     : {expense_status}")
    print(f"Savings Status     : {savings_status}")
