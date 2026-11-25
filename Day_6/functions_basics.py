# Day 6 - Functions Basics

def greet_user(name):
    print(f"Welcome back, {name}!")


def calc_savings(income, expense):
    savings = income - expense
    return savings


def get_min_max(amounts):
    # Returning multiple values (comes back as a tuple)
    return min(amounts), max(amounts)


greet_user("Dhanush")

saved = calc_savings(30000, 18500)
print("Monthly savings:", saved)

expenses = [450, 1200, 150, 800, 300]
low, high = get_min_max(expenses)
print(f"Lowest: ₹{low} | Highest: ₹{high}")
