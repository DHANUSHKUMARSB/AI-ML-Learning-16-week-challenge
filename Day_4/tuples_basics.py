# Day 4 - Tuples Basics

bank_account = ("SBI", "Savings", 123456)
print("Bank tuple:", bank_account)
print("Bank name :", bank_account[0])
print("Acc type  :", bank_account[1])

# Unpacking tuple into variables
bank_name, acc_type, acc_no = bank_account
print(f"You have a {acc_type} account in {bank_name} (No: {acc_no})")

# Single-element tuple needs a trailing comma!
single_tag = ("UPI",)
not_a_tuple = ("UPI")
print("single_tag type :", type(single_tag))
print("not_a_tuple type:", type(not_a_tuple))

# Tuple methods: only count() and index()
categories = ("Food", "Travel", "Food", "Bills")
print("Food count:", categories.count("Food"))
print("Travel idx:", categories.index("Travel"))
