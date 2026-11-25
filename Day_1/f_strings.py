# Day 1 - F-Strings

merchant = "Swiggy"
amount = 450.756
income = 35000
savings = 12500

# Basic f-string
print(f"Paid ₹{amount} to {merchant}")

# Decimal formatting and comma separator
print(f"Exact bill: ₹{amount:.2f}")
print(f"Monthly income: ₹{income:,}")

# Expressions directly inside {}
savings_pct = (savings / income) * 100
print(f"Savings rate: {savings_pct:.1f}% (Yearly savings: ₹{savings * 12:,})")

# Padding / alignment for simple receipts
print(f"{'Item':<12}{'Amount':>10}")
print("-" * 22)
print(f"{'Food':<12}{450:>10.2f}")
print(f"{'Travel':<12}{250:>10.2f}")
