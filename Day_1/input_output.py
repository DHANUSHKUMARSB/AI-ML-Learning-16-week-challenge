# Day 1 - Input and Output

name = input("Enter your name: ")
if len(name) == 0:
    name = "Dhanush"

# input() always returns a string, so we convert to int or float
salary = int(input("Enter your monthly salary: "))
rent = float(input("Enter your monthly rent: "))

remaining = salary - rent

print("--- Monthly Summary ---")
print("User", name, sep=": ")
print("Salary:", salary, end=" | ")
print("Rent:", rent)
print("Left after rent:", remaining)
