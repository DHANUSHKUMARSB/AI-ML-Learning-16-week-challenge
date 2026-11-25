# Day 13 Practical Task - Search and Sort Transaction Records

transactions = [
    {"id": 104, "merchant": "Amazon", "category": "Shopping", "amount": 1200},
    {"id": 101, "merchant": "Swiggy", "category": "Food", "amount": 450},
    {"id": 105, "merchant": "Rapido", "category": "Travel", "amount": 150},
    {"id": 102, "merchant": "Rent", "category": "Housing", "amount": 8000},
    {"id": 103, "merchant": "Zomato", "category": "Food", "amount": 320},
]


def sort_by_amount(txns):
    # Bubble sort on list of dicts by amount
    arr = txns[:]
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j]["amount"] > arr[j + 1]["amount"]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def binary_search_by_id(sorted_txns, target_id):
    low = 0
    high = len(sorted_txns) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_txns[mid]["id"] == target_id:
            return sorted_txns[mid]
        elif sorted_txns[mid]["id"] < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return None


def filter_category(txns, category):
    return [t for t in txns if t["category"].lower() == category.lower()]


print("--- Sorted by Amount (Low to High) ---")
by_amt = sort_by_amount(transactions)
for t in by_amt:
    print(f"#{t['id']} | {t['merchant']:<8} | {t['category']:<9} | ₹{t['amount']}")

print("\n--- Binary Search by ID (103) ---")
by_id = sorted(transactions, key=lambda t: t["id"])
found = binary_search_by_id(by_id, 103)
print("Found:", found)

print("\n--- Linear Filter: Food ---")
for t in filter_category(transactions, "Food"):
    print(t)
