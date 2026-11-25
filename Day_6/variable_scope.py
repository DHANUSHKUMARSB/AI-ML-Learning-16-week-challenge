# Day 6 - Variable Scope (Local vs Global)

currency = "INR"  # global variable
wallet_balance = 2000


def show_expense(amount):
    # local variable - only exists inside this function
    label = "Expense"
    print(f"{label}: {currency} {amount}")


def spend_from_wallet(amount):
    # Reading global is fine, modifying requires `global`
    global wallet_balance
    if amount <= wallet_balance:
        wallet_balance -= amount
        print(f"Spent {amount}. Balance left: {wallet_balance}")
    else:
        print("Not enough balance")


# Usually better to pass and return values instead of mutating globals
def safe_spend(balance, amount):
    if amount <= balance:
        return balance - amount
    return balance


show_expense(450)
spend_from_wallet(350)
print("Global wallet_balance now:", wallet_balance)

new_bal = safe_spend(wallet_balance, 500)
print("Returned balance (safe way):", new_bal)
