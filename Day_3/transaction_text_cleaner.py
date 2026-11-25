# Day 3 Practical Task - Transaction Text Cleaner

raw_transactions = [
    "  SWIGGY, 450 , FOOD  ",
    " upi-UBER ,  250.50, travel ",
    "  ZOMATO!! , 300 , food ",
    "AMAZON   , 1200,  SHOPPING "
]

print("Cleaned Transactions:\n")

for raw in raw_transactions:
    cleaned_line = raw.strip().lower()
    cleaned_line = cleaned_line.replace("upi-", "").replace("!", "")
    parts = cleaned_line.split(",")

    merchant = " ".join(parts[0].split()).title()
    amount = float(parts[1].strip())
    category = parts[2].strip().title()

    print(f"Merchant: {merchant:<10} | Amount: ₹{amount:>8.2f} | Category: {category}")
