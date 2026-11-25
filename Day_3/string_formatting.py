# Day 3 - String Formatting

merchant = "Rapido"
amount = 149.5
category = "Travel"

# 1. f-strings (modern and easiest)
print(f"Paid ₹{amount:.2f} to {merchant} ({category})")

# 2. .format() method
print("Paid ₹{:.2f} to {} ({})".format(amount, merchant, category))
print("Category: {cat} | Merchant: {m}".format(m=merchant, cat=category))

# 3. Old % style (good to recognize when reading older code)
print("Paid Rs.%.2f to %s" % (amount, merchant))

# Table formatting with alignment
print("\n" + f"{'MERCHANT':<12}{'CATEGORY':<12}{'AMOUNT':>10}")
print("-" * 34)
print(f"{'Swiggy':<12}{'Food':<12}{450.00:>10.2f}")
print(f"{'Uber':<12}{'Travel':<12}{230.50:>10.2f}")
print(f"{'Netflix':<12}{'Media':<12}{499.00:>10.2f}")
