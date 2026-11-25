# Day 12 - Abstraction (ABC & @abstractmethod)

from abc import ABC, abstractmethod


class BaseTransaction(ABC):
    def __init__(self, amount, category):
        self.amount = amount
        self.category = category

    @abstractmethod
    def display(self):
        pass

    @abstractmethod
    def signed_amount(self):
        pass


class Expense(BaseTransaction):
    def display(self):
        print(f"Expense -> {self.category}: -₹{self.amount}")

    def signed_amount(self):
        return -self.amount


class Income(BaseTransaction):
    def display(self):
        print(f"Income  -> {self.category}: +₹{self.amount}")

    def signed_amount(self):
        return self.amount


# BaseTransaction(100, "Test")  # TypeError: can't instantiate abstract class

txns = [Income(25000, "Salary"), Expense(600, "Food"), Expense(350, "Travel")]
net = 0
for t in txns:
    t.display()
    net += t.signed_amount()

print("Net balance:", net)
