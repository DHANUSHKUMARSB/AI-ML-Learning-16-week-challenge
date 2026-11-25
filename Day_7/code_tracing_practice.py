# Day 7 - Code Tracing Practice

# Trace 1: List aliasing vs slicing
a = [10, 20, 30]
b = a
c = a[:]
b[1] = 99
c.append(40)
# Prediction: a=[10, 99, 30], b=[10, 99, 30], c=[10, 20, 30, 40]
print("Trace 1:", a, b, c)

# Trace 2: String slicing & immutability
s = "FINANCE"
res = s[1:5][::-1]
# s[1:5] is 'INAN', reversed is 'NANI'
print("Trace 2:", res)

# Trace 3: Loop with dict accumulation
items = [("Food", 100), ("Travel", 50), ("Food", 200)]
totals = {}
for k, v in items:
    totals[k] = totals.get(k, 0) + v
print("Trace 3:", totals)

# Trace 4: Scope shadowing
x = 50
def change():
    x = 10
    return x + 5

out = change()
# Global x stays 50, out is 15
print("Trace 4: out =", out, "| global x =", x)
