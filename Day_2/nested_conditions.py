# Day 2 - Nested Conditions

card_active = True
pin_entered = 1234
correct_pin = 1234
balance = 4000
withdraw_amount = 1500
daily_atm_limit = 2000

if card_active:
    if pin_entered == correct_pin:
        if withdraw_amount <= balance:
            if withdraw_amount <= daily_atm_limit:
                balance -= withdraw_amount
                print(f"Dispensed ₹{withdraw_amount}. Remaining balance: ₹{balance}")
            else:
                print(f"Cannot withdraw more than daily limit ₹{daily_atm_limit}")
        else:
            print("Not enough balance in account")
    else:
        print("Incorrect PIN entered")
else:
    print("Your debit card is blocked")
