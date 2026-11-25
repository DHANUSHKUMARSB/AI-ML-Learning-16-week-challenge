# Day 12 - Polymorphism

class UPIPayment:
    def pay(self, amount):
        print(f"Paid ₹{amount} via UPI (instant, ₹0 fee)")


class CreditCardPayment:
    def pay(self, amount):
        fee = round(amount * 0.02, 2)
        print(f"Paid ₹{amount} + ₹{fee} fee via Credit Card")


class CashPayment:
    def pay(self, amount):
        print(f"Paid ₹{amount} in Cash")


# Same interface .pay() works across different payment objects
def checkout(payment_method, bill_amount):
    payment_method.pay(bill_amount)


methods = [UPIPayment(), CreditCardPayment(), CashPayment()]
for m in methods:
    checkout(m, 1000)
