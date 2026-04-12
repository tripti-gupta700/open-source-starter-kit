# Includes edge case handling and complexity analysis

def linear_search(arr, target):
    # Empty array
    if not arr:
        return -1

    for i in range(len(arr)):
        if arr[i] == target:
            return i  # returns first occurrence

    # Element not found
    return -1


# Example usage
arr = [10, 20, 30, 20, 50]
target = 20

result = linear_search(arr, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")


"""
Time Complexity:
Best Case: O(1)
Worst Case: O(n)

Space Complexity:
O(1)
"""