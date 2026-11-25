# Day 12 Practical Task - Finance Management System

from abc import ABC, abstractmethod


class Transaction(ABC):
    def __init__(self, txn_id, category, amount):
        self.txn_id = txn_id
        self.category = category
        self.amount = amount

    @property
    def amount(self):
        return self.__amount

    @amount.setter
    def amount(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Amount must be a positive number")
        self.__amount = value

    @abstractmethod
    def display(self):
        pass

    @abstractmethod
    def effect(self):
        pass


class Income(Transaction):
    def display(self):
        print(f"[#{self.txn_id}] INCOME  | {self.category:<10} | +₹{self.amount:.2f}")

    def effect(self):
        return self.amount


class Expense(Transaction):
    def __init__(self, txn_id, category, amount, mode="UPI"):
        super().__init__(txn_id, category, amount)
        self.mode = mode

    def display(self):
        print(f"[#{self.txn_id}] EXPENSE | {self.category:<10} | -₹{self.amount:.2f} ({self.mode})")

    def effect(self):
        return -self.amount


class FinanceManager:
    # Composition: FinanceManager owns a list of Transaction objects
    def __init__(self, owner):
        self.owner = owner
        self.transactions = []

    def add_transaction(self, txn):
        self.transactions.append(txn)

    def show_report(self):
        print(f"=== Finance Report for {self.owner} ===")
        total_income = 0
        total_expense = 0

        for txn in self.transactions:
            txn.display()
            val = txn.effect()
            if val > 0:
                total_income += val
            else:
                total_expense += abs(val)

        print("-" * 45)
        print(f"Total Income : ₹{total_income:.2f}")
        print(f"Total Expense: ₹{total_expense:.2f}")
        print(f"Net Balance  : ₹{total_income - total_expense:.2f}")


manager = FinanceManager("Dhanush")
manager.add_transaction(Income(1, "Salary", 35000))
manager.add_transaction(Income(2, "Freelance", 5000))
manager.add_transaction(Expense(3, "Rent", 8500, "Bank"))
manager.add_transaction(Expense(4, "Food", 1450, "UPI"))
manager.add_transaction(Expense(5, "Travel", 600, "UPI"))

manager.show_report()
