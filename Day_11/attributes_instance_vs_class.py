# Day 11 - Instance Attributes vs Class Attributes

class Wallet:
    # Class attribute: shared by all instances
    currency = "INR"
    total_wallets = 0

    def __init__(self, owner, balance):
        # Instance attributes: unique to each object
        self.owner = owner
        self.balance = balance
        Wallet.total_wallets += 1

    def show(self):
        print(f"{self.owner}'s Wallet: {self.currency} {self.balance}")


w1 = Wallet("Dhanush", 5000)
w2 = Wallet("Arun", 3200)

w1.show()
w2.show()
print("Total wallets created:", Wallet.total_wallets)

# Changing class attribute updates it for all instances that didn't override it
Wallet.currency = "₹"
w1.show()
w2.show()
