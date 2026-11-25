# Day 13 - Linear Search

def linear_search(amounts, target):
    for idx in range(len(amounts)):
        if amounts[idx] == target:
            return idx
    return -1


def search_by_category(txns, category):
    matches = []
    for t in txns:
        if t["category"].lower() == category.lower():
            matches.append(t)
    return matches


amounts = [450, 1200, 300, 800, 150]
print("Index of 800:", linear_search(amounts, 800))
print("Index of 999:", linear_search(amounts, 999))

records = [
    {"merchant": "Swiggy", "category": "Food", "amount": 450},
    {"merchant": "Uber", "category": "Travel", "amount": 250},
    {"merchant": "Zomato", "category": "Food", "amount": 320},
]
print("Food transactions:", search_by_category(records, "food"))
