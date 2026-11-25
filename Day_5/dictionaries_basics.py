# Day 5 - Dictionaries Basics

txn = {
    "merchant": "Swiggy",
    "amount": 450,
    "category": "Food",
    "payment_method": "UPI"
}

# Accessing values
print("Merchant:", txn["merchant"])
print("Amount  :", txn["amount"])

# Safer access with .get() so missing keys don't crash with KeyError
print("Note    :", txn.get("note", "No note added"))

# Adding and updating keys
txn["amount"] = 480
txn["city"] = "Bengaluru"
print("Updated txn:", txn)

# Removing keys
removed_mode = txn.pop("payment_method")
print("Removed payment_method:", removed_mode)

del txn["city"]
print("Final dict:", txn)
