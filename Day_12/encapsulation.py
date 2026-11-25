# Day 12 - Encapsulation (Private attributes & @property)

class Transaction:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount  # calls the setter below

    @property
    def amount(self):
        return self.__amount

    @amount.setter
    def amount(self, value):
        if value <= 0:
            print(f"Invalid amount ({value})! Keeping old value or setting 0.")
            if not hasattr(self, "_Transaction__amount"):
                self.__amount = 0
        else:
            self.__amount = value

    def display(self):
        print(f"{self.category}: ₹{self.amount}")


t = Transaction("Food", 500)
t.display()

t.amount = 750
print("Updated amount:", t.amount)

t.amount = -100  # blocked by setter validation
print("After invalid update:", t.amount)
