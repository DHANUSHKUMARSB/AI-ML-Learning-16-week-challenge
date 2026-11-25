# Day 2 - elif Ladder

income = 30000
expenses = 19500

savings = income - expenses
savings_pct = (savings / income) * 100

if savings_pct >= 40:
    grade = "Excellent"
elif savings_pct >= 25:
    grade = "Good"
elif savings_pct >= 10:
    grade = "Average"
elif savings_pct > 0:
    grade = "Needs Improvement"
else:
    grade = "Overspending"

print(f"Savings: ₹{savings} ({savings_pct:.1f}%)")
print(f"Status : {grade}")
