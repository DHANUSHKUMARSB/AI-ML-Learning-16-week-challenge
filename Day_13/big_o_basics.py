# Day 13 - Big-O Complexity Basics

# O(1) - Constant time: always takes 1 step regardless of list size
def get_first_transaction(txns):
    if len(txns) == 0:
        return None
    return txns[0]


# O(n) - Linear time: checks each element once
def sum_transactions(txns):
    total = 0
    steps = 0
    for amt in txns:
        total += amt
        steps += 1
    return total, steps


# O(n^2) - Quadratic time: nested loop (e.g., finding duplicate amounts)
def has_duplicate_naive(txns):
    steps = 0
    found = False
    n = len(txns)
    for i in range(n):
        for j in range(i + 1, n):
            steps += 1
            if txns[i] == txns[j]:
                found = True
    return found, steps


sample = [450, 1200, 300, 800, 450, 150]
print("O(1) first item:", get_first_transaction(sample))

total, lin_steps = sum_transactions(sample)
print(f"O(n) sum={total} in {lin_steps} steps (n={len(sample)})")

dup, quad_steps = has_duplicate_naive(sample)
print(f"O(n^2) duplicate={dup} in {quad_steps} pair checks")
