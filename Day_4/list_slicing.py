# Day 4 - List Slicing

daily_spending = [200, 450, 120, 800, 350, 600, 150]

# Basic slicing
first_three_days = daily_spending[:3]
weekend_spending = daily_spending[-2:]
mid_week = daily_spending[2:5]

print("First 3 days:", first_three_days)
print("Weekend     :", weekend_spending)
print("Mid week    :", mid_week)

# Step slicing and reversing
print("Alternate days:", daily_spending[::2])
print("Reversed list :", daily_spending[::-1])

# Copying a list with slicing so changes don't affect original
backup = daily_spending[:]
backup[0] = 999
print("Original:", daily_spending)
print("Backup  :", backup)
