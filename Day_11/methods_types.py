# Day 11 - Instance, Class, and Static Methods

class Expense:
    currency = "INR"

    def __init__(self, category, amount):
        self.category = category
        self.amount = amount

    # Instance method: works with self (a specific object)
    def display(self):
        print(f"{self.category}: {Expense.currency} {self.amount}")

    # Class method: works with cls (the class itself)
    @classmethod
    def change_currency(cls, new_currency):
        cls.currency = new_currency

    # Static method: helper logic tied to class, doesn't need self or cls
    @staticmethod
    def is_valid_amount(amount):
        return amount > 0


e1 = Expense("Food", 250)
e1.display()

Expense.change_currency("USD")
e1.display()

print("Is 100 valid?", Expense.is_valid_amount(100))
print("Is -50 valid?", Expense.is_valid_amount(-50))
