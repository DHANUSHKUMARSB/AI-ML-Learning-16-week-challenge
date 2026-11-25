# Day 12 - Inheritance

class Transaction:
    def __init__(self, amount, category):
        self.amount = amount
        self.category = category

    def display(self):
        print(f"Amount: ₹{self.amount} | Category: {self.category}")


class Expense(Transaction):
    def __init__(self, amount, category, payment_mode="UPI"):
        super().__init__(amount, category)
        self.payment_mode = payment_mode

    def display(self):
        print(f"[EXPENSE] ₹{self.amount} on {self.category} via {self.payment_mode}")


class Income(Transaction):
    def __init__(self, amount, category, source="Bank"):
        super().__init__(amount, category)
        self.source = source

    def display(self):
        print(f"[INCOME] +₹{self.amount} from {self.category} ({self.source})")


e1 = Expense(500, "Food", "UPI")
i1 = Income(30000, "Salary", "NEFT")

e1.display()
i1.display()
print("Is e1 a Transaction?", isinstance(e1, Transaction))
