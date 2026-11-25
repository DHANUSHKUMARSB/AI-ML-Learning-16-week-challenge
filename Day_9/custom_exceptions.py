# Day 9 - Custom Exceptions

class InvalidTransactionError(Exception):
    pass


class InsufficientBalanceError(Exception):
    pass


def process_payment(balance, amount):
    if amount <= 0:
        raise InvalidTransactionError("Amount must be greater than 0")
    if amount > balance:
        raise InsufficientBalanceError(f"Short by ₹{amount - balance}")
    return balance - amount


current_bal = 1000
test_amounts = [350, -50, 1500]

for amt in test_amounts:
    try:
        current_bal = process_payment(current_bal, amt)
        print(f"Paid ₹{amt}. New balance: ₹{current_bal}")
    except InvalidTransactionError as e:
        print("Invalid transaction:", e)
    except InsufficientBalanceError as e:
        print("Insufficient balance:", e)
