# Day 9 Practical Task - Robust Transaction Input System

class InvalidTransactionError(Exception):
    pass


class InsufficientBalanceError(Exception):
    pass


def validate_amount(amount, balance):
    if amount <= 0:
        raise InvalidTransactionError("Transaction amount must be positive.")
    if amount > balance:
        raise InsufficientBalanceError("You don't have enough balance, try a smaller amount.")
    return amount


def get_valid_amount(balance):
    while True:
        try:
            amount = float(input("Enter the amount: "))
            return validate_amount(amount, balance)
        except ValueError:
            print("Invalid numeric input. Try again.")
        except InvalidTransactionError as e:
            print(e)
        except InsufficientBalanceError as e:
            print(e)
        finally:
            print("-" * 25)


def create_transaction():
    balance = 1000.0
    print(f"Welcome! Current Balance: ₹{balance:.2f}\n")

    category = input("Enter transaction category: ").strip()
    if len(category) == 0:
        category = "General"

    amount = get_valid_amount(balance)
    balance -= amount

    print(f"\n₹{amount:.2f} debited for {category}")
    print(f"Remaining balance: ₹{balance:.2f}")
    print("Transaction process completed.")


if __name__ == "__main__":
    create_transaction()
