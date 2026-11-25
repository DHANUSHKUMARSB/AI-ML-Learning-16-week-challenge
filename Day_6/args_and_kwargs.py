# Day 6 - *args and **kwargs

# *args packs extra positional arguments into a tuple
def calculate_total(*amounts):
    total = 0
    for amt in amounts:
        total += amt
    return total


# **kwargs packs extra keyword arguments into a dict
def build_receipt(**details):
    print("--- Receipt ---")
    for key, value in details.items():
        print(f"{key}: {value}")


# Combining regular param + *args + **kwargs
def log_monthly_summary(user, *amounts, **meta):
    total = sum(amounts)
    month = meta.get("month", "Unknown")
    cat = meta.get("category", "All")
    print(f"{user} spent ₹{total} in {month} ({cat})")


print("Total 1:", calculate_total(100, 250, 450))
print("Total 2:", calculate_total(1200, 800))

build_receipt(merchant="Zomato", amount=320, category="Food", mode="UPI")
log_monthly_summary("Dhanush", 450, 250, 300, month="November", category="Food")
