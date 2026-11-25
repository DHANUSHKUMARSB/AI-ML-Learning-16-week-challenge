# Day 6 - Default and Keyword Arguments

def create_expense(merchant, amount, category="General", payment_mode="UPI"):
    return {
        "merchant": merchant,
        "amount": amount,
        "category": category,
        "payment_mode": payment_mode
    }


# Positional + defaults
t1 = create_expense("Tea Stall", 30)
print("t1:", t1)

# Overriding one default with keyword argument
t2 = create_expense("Swiggy", 450, category="Food")
print("t2:", t2)

# All keyword arguments (order doesn't matter)
t3 = create_expense(payment_mode="Card", amount=1200, merchant="Amazon", category="Shopping")
print("t3:", t3)


# Watch out: never use mutable list [] as a default argument!
# Use None instead and create a fresh list inside
def add_expense(amount, expense_list=None):
    if expense_list is None:
        expense_list = []
    expense_list.append(amount)
    return expense_list


print("Fresh list 1:", add_expense(200))
print("Fresh list 2:", add_expense(500))
