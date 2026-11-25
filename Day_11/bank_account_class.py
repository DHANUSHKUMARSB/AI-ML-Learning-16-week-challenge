# Day 11 Practical Task - Bank Account Class

class BankAccount:
    bank_name = "SBI"

    def __init__(self, holder_name, account_no, balance=0):
        self.holder_name = holder_name
        self.account_no = account_no
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        self.history.append(f"+₹{amount} (Deposit)")
        print(f"Deposited ₹{amount}. New balance: ₹{self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if amount > self.balance:
            print("Insufficient balance!")
            return
        self.balance -= amount
        self.history.append(f"-₹{amount} (Withdraw)")
        print(f"Withdrew ₹{amount}. New balance: ₹{self.balance}")

    def transfer(self, other_account, amount):
        if amount <= 0 or amount > self.balance:
            print("Transfer failed: invalid amount or low balance.")
            return
        self.balance -= amount
        other_account.balance += amount
        self.history.append(f"-₹{amount} (To {other_account.holder_name})")
        other_account.history.append(f"+₹{amount} (From {self.holder_name})")
        print(f"Transferred ₹{amount} to {other_account.holder_name}")

    def print_statement(self):
        print(f"\n--- {BankAccount.bank_name} Statement: {self.holder_name} ({self.account_no}) ---")
        for entry in self.history:
            print(" ", entry)
        print(f"Current Balance: ₹{self.balance}")


acc1 = BankAccount("Dhanush", "SB1001", 5000)
acc2 = BankAccount("Karthik", "SB1002", 1500)

acc1.deposit(2000)
acc1.withdraw(800)
acc1.transfer(acc2, 1200)
acc1.withdraw(10000)  # should warn

acc1.print_statement()
acc2.print_statement()
