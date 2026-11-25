# Day 4 - Lists Basics

expenses = [450, 1200, 300, 800, 150]
merchants = ["Swiggy", "Amazon", "Zomato", "Uber", "Rapido"]

print("All expenses:", expenses)
print("Total count :", len(expenses))

# Positive and negative indexing
print("First merchant:", merchants[0])
print("Last merchant :", merchants[-1])

# Checking membership
print("Is 'Uber' in merchants?", "Uber" in merchants)
print("Is 500 in expenses?", 500 in expenses)

# Updating an item in place (lists are mutable)
expenses[2] = 350
print("Updated expenses:", expenses)

# Looping through a list
total = 0
for amt in expenses:
    total += amt
print("Total spent:", total)
