# Day 13 - Binary Search (Requires Sorted List)

def binary_search(sorted_nums, target):
    low = 0
    high = len(sorted_nums) - 1
    steps = 0

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        if sorted_nums[mid] == target:
            return mid, steps
        elif sorted_nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, steps


def binary_search_recursive(nums, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if nums[mid] == target:
        return mid
    elif nums[mid] < target:
        return binary_search_recursive(nums, target, mid + 1, high)
    else:
        return binary_search_recursive(nums, target, low, mid - 1)


sorted_amounts = [120, 250, 300, 450, 600, 800, 1200, 1500, 2400, 5000]

idx, steps = binary_search(sorted_amounts, 1200)
print(f"Found 1200 at index {idx} in {steps} steps")

idx_missing, steps_missing = binary_search(sorted_amounts, 999)
print(f"999 result: {idx_missing} (took {steps_missing} steps)")

print("Recursive find 300:", binary_search_recursive(sorted_amounts, 300, 0, len(sorted_amounts) - 1))
