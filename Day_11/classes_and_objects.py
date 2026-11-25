# Day 11 - Classes and Objects

class Expense:
    def set_details(self, category, amount, payment_method):
        self.category = category
        self.amount = amount
        self.payment_method = payment_method

    def display(self):
        print(f"{self.category} | ₹{self.amount} | {self.payment_method}")


# Creating objects (instances) of Expense
e1 = Expense()
e1.set_details("Food", 250, "UPI")

e2 = Expense()
e2.set_details("Travel", 500, "Cash")

e1.display()
e2.display()

print("e1 is an Expense?", isinstance(e1, Expense))
print("Same object?", e1 is e2)
