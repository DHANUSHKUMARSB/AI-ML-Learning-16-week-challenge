# Day 5 - Set Operations

jan_categories = {"Food", "Travel", "Shopping", "Rent"}
feb_categories = {"Food", "Travel", "Entertainment", "Health"}

# Union: all categories across both months
print("Union (|):", jan_categories | feb_categories)

# Intersection: common categories in both months
print("Intersection (&):", jan_categories & feb_categories)

# Difference: in Jan but not in Feb
print("Only Jan (jan - feb):", jan_categories - feb_categories)
print("Only Feb (feb - jan):", feb_categories - jan_categories)

# Symmetric difference: in one month only, not both
print("Symmetric Diff (^):", jan_categories ^ feb_categories)

# Subset check
essentials = {"Food", "Rent"}
print("Are essentials all in Jan?", essentials.issubset(jan_categories))
