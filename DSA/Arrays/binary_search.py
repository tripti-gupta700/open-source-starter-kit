# Problem: Binary Search
# Difficulty: Easy-Medium (DSA Intermediate)
# Approach: Divide and conquer / Two-pointer
# Time Complexity: O(log n)
# Space Complexity: O(1) for iterative, O(log n) for recursive (call stack)
#
# Problem Statement:
# Given a sorted array and a target value, return the index of the target.
# If target not found, return -1.
# Example: [1, 3, 5, 7, 9], target=5 -> 2

def binary_search_iterative(arr, target):
    """
    Iterative binary search.
    More space-efficient (no recursion overhead).
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1  # Search right half
        else:
            right = mid - 1  # Search left half

    return -1  # Not found


def binary_search_recursive(arr, target, left, right):
    """
    Recursive binary search.
    More elegant but uses extra stack space.
    """
    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


def binary_search_leftmost(arr, target):
    """
    Find leftmost (first) occurrence of target.
    Useful when duplicates exist.
    """
    left, right = 0, len(arr) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            result = mid
            right = mid - 1  # Continue searching left
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result


def binary_search_rightmost(arr, target):
    """
    Find rightmost (last) occurrence of target.
    """
    left, right = 0, len(arr) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            result = mid
            left = mid + 1  # Continue searching right
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result


# ---- Test Cases ----
if __name__ == "__main__":
    test_cases = [
        ([1, 3, 5, 7, 9, 11, 13], 5, 2),
        ([1, 3, 5, 7, 9, 11, 13], 1, 0),
        ([1, 3, 5, 7, 9, 11, 13], 13, 6),
        ([1, 3, 5, 7, 9, 11, 13], 6, -1),
        ([1], 1, 0),
        ([1], 2, -1),
    ]

    print("Iterative Binary Search:")
    for arr, target, expected in test_cases:
        result = binary_search_iterative(arr, target)
        status = "✓" if result == expected else "✗"
        print(f"  {status} {arr}, target={target} -> {result}")

    print("\nRecursive Binary Search:")
    for arr, target, expected in test_cases:
        result = binary_search_recursive(arr, target, 0, len(arr) - 1)
        status = "✓" if result == expected else "✗"
        print(f"  {status} {arr}, target={target} -> {result}")

    print("\nWith Duplicates:")
    arr_dup = [1, 2, 2, 2, 3, 4, 5]
    target = 2
    print(f"  Array: {arr_dup}, Target: {target}")
    print(f"  Leftmost occurrence: {binary_search_leftmost(arr_dup, target)}")
    print(f"  Rightmost occurrence: {binary_search_rightmost(arr_dup, target)}")
