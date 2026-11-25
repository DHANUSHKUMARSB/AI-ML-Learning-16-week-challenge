# Day 3 - Strings Basics

merchant = "Swiggy"
note = 'Lunch order from office'

# Multiline string for receipt
receipt = """
Store: Amazon India
Item : USB-C Cable
Total: ₹499
"""
print(receipt)

# String length and membership
print("Length of merchant:", len(merchant))
print("'wig' in merchant:", "wig" in merchant)

# Concatenation and repetition
tag = "[FOOD] "
print(tag + merchant)
print("=" * 20)

# Strings are immutable - you cannot do merchant[0] = "s"
fixed_merchant = "s" + merchant[1:]
print("Modified copy:", fixed_merchant)
