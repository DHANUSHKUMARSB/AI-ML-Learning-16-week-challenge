# Day 6 - lambda, map, and filter

amounts = [100, 450, 700, 1200, 250, 80]

# Simple lambda function
add_gst = lambda amt: round(amt * 1.18, 2)
print("With 18% GST on 500:", add_gst(500))

# map(): transform every item in a list
discounted = list(map(lambda x: round(x * 0.9, 2), amounts))
print("After 10% discount:", discounted)

# filter(): keep only items matching a condition
high_expenses = list(filter(lambda x: x > 400, amounts))
print("Expenses > 400:", high_expenses)

# Using lambda as sort key on list of dicts
txns = [
    {"merchant": "Swiggy", "amount": 450},
    {"merchant": "Rapido", "amount": 120},
    {"merchant": "Amazon", "amount": 1200}
]
sorted_txns = sorted(txns, key=lambda t: t["amount"], reverse=True)
print("Sorted high to low:", sorted_txns)
