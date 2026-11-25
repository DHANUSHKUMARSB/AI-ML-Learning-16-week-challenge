# Day 4 - Mutability vs Immutability

# Lists are mutable (can change in place)
list_a = [100, 200, 300]
list_b = list_a          # both point to same list in memory!
list_b.append(400)

print("list_a:", list_a)
print("list_b:", list_b)
print("Same id?", id(list_a) == id(list_b))

# To avoid modifying original, make a copy
list_c = list_a.copy()
list_c.append(500)
print("After copy -> list_a:", list_a, "| list_c:", list_c)

# Tuples and strings are immutable
fixed_limits = (5000, 2000, 3000)
print("Tuple id before:", id(fixed_limits))

# You can't do fixed_limits[0] = 6000 (raises TypeError)
# Creating a new tuple gives a new memory object
fixed_limits = (6000, 2000, 3000)
print("Tuple id after :", id(fixed_limits))
