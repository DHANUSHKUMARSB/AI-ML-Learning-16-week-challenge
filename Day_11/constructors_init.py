# Day 11 - Constructors (__init__) and __str__

class Expense:
    def __init__(self, category, amount, payment_method="UPI"):
        self.category = category
        self.amount = amount
        self.payment_method = payment_method

    def __str__(self):
        return f"Expense({self.category}, ₹{self.amount}, {self.payment_method})"

    def apply_cashback(self, cashback):
        if cashback > 0 and cashback < self.amount:
            self.amount -= cashback


e1 = Expense("Food", 450)
e2 = Expense("Shopping", 1200, "Card")

print(e1)
print(e2)

e1.apply_cashback(50)
print("After ₹50 cashback:", e1)
