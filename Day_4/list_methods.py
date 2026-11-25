# Day 4 - List Methods

transactions = [450, 1200, 300, 800]
print("Start:", transactions)

# Adding items
transactions.append(650)
print("After append(650):", transactions)

transactions.insert(1, 250)
print("After insert(1, 250):", transactions)

transactions.extend([150, 450])
print("After extend([150, 450]):", transactions)

# Removing items
transactions.remove(1200)  # removes first match
print("After remove(1200):", transactions)

last_item = transactions.pop()
print("Popped:", last_item, "| Now:", transactions)

# Searching and counting
print("Count of 450:", transactions.count(450))
print("Index of 300:", transactions.index(300))

# Sorting vs sorted()
transactions.sort()
print("Sorted ascending :", transactions)

transactions.reverse()
print("Reversed         :", transactions)
