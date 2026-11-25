# Day 3 - String Indexing and Slicing

txn_code = "TXN-20261125-SWIGGY-0450"

# Positive and negative indexing
print("First char:", txn_code[0])
print("Last char :", txn_code[-1])

# Slicing [start:stop] (stop is excluded)
prefix = txn_code[0:3]
txn_date = txn_code[4:12]
year = txn_date[:4]
month = txn_date[4:6]
day = txn_date[6:]

print("Prefix:", prefix)
print(f"Date  : {day}/{month}/{year}")

# Step slicing and reversing
print("Every 2nd char:", prefix[::2])
print("Reversed code :", txn_code[::-1])

# Masking account number using slicing
account_no = "384910294857"
masked = "*" * (len(account_no) - 4) + account_no[-4:]
print("Masked A/C:", masked)
