# Day 5 - Sets Basics

raw_categories = ["Food", "Travel", "Food", "Shopping", "Travel", "Food"]

# Creating a set removes duplicates automatically
unique_categories = set(raw_categories)
print("Unique categories:", unique_categories)
print("Count:", len(unique_categories))

# Adding and removing items
unique_categories.add("Entertainment")
unique_categories.add("Food")  # duplicate ignored
print("After add:", unique_categories)

# remove() raises KeyError if missing, discard() does not
unique_categories.remove("Shopping")
unique_categories.discard("Health")  # safe even if not present
print("After removals:", unique_categories)

# Fast membership check
print("Is 'Food' in set?", "Food" in unique_categories)
