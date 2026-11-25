# Day 1 - Variables in Python

user_name = "Dhanush"
age = 22
monthly_budget = 15000
is_student = False

print("Name:", user_name)
print("Age:", age)
print("Monthly Budget:", monthly_budget)
print("Student:", is_student)

# Reassigning variables (Python is dynamically typed)
monthly_budget = 18000
print("Updated budget:", monthly_budget)

# Multiple assignment in one line
food_limit, travel_limit, shopping_limit = 5000, 2000, 3000
print("Limits -> Food:", food_limit, "Travel:", travel_limit, "Shopping:", shopping_limit)

# Same value to multiple variables
rent = electricity = water = 0
rent = 6500
print("Rent:", rent, "Electricity:", electricity)

# Swapping two variables without a temp variable
savings = 4000
expenses = 11000
savings, expenses = expenses, savings
print("After swap -> savings:", savings, "expenses:", expenses)
