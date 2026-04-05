# Problem: Merge Sort
# Difficulty: Medium (DSA Intermediate)
# Approach: Divide and Conquer / Recursion
# Time Complexity: O(n log n) in all cases
# Space Complexity: O(n) for temporary arrays
#
# Problem Statement:
# Implement Merge Sort algorithm to sort an array.
# Merge Sort is a stable, divide-and-conquer sorting algorithm.
# Example: [38, 27, 43, 3, 9, 82, 10] -> [3, 9, 10, 27, 38, 43, 82]

def merge(left, right):
    """
    Merge two sorted arrays into one sorted array.
    """
    result = []
    i = j = 0

    # Compare elements from left and right arrays
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(arr):
    """
    Merge Sort using divide and conquer approach.
    Divides array in half recursively, then merges sorted halves.
    """
    # Base case: arrays with 0 or 1 element are already sorted
    if len(arr) <= 1:
        return arr

    # Divide: split into two halves
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    # Conquer: recursively sort both halves
    left = merge_sort(left)
    right = merge_sort(right)

    # Combine: merge the sorted halves
    return merge(left, right)


def merge_sort_inplace(arr, left=0, right=None):
    """
    In-place merge sort (modifies original array).
    Space complexity: O(log n) for recursion stack only.
    """
    if right is None:
        right = len(arr) - 1

    if left < right:
        mid = (left + right) // 2

        # Sort left half
        merge_sort_inplace(arr, left, mid)
        # Sort right half
        merge_sort_inplace(arr, mid + 1, right)
        # Merge sorted halves
        merge_inplace(arr, left, mid, right)

    return arr


def merge_inplace(arr, left, mid, right):
    """
    Merge two sorted subarrays in-place.
    """
    # Create temporary arrays
    left_arr = arr[left:mid + 1]
    right_arr = arr[mid + 1:right + 1]

    i = j = 0
    k = left

    # Merge back into original array
    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            j += 1
        k += 1

    # Add remaining elements
    while i < len(left_arr):
        arr[k] = left_arr[i]
        i += 1
        k += 1

    while j < len(right_arr):
        arr[k] = right_arr[j]
        j += 1
        k += 1


def is_sorted(arr):
    """
    Helper function to verify if array is sorted.
    """
    return all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))


# ---- Test Cases ----
if __name__ == "__main__":
    test_cases = [
        [38, 27, 43, 3, 9, 82, 10],
        [5, 2, 8, 1, 9],
        [1, 2, 3, 4, 5],  # Already sorted
        [5, 4, 3, 2, 1],  # Reverse sorted
        [1],               # Single element
        [],                # Empty
        [3, 3, 1, 2, 3],   # Duplicates
    ]

    print("Merge Sort (Non-place):")
    for arr in test_cases:
        sorted_arr = merge_sort(arr.copy())
        status = "✓" if is_sorted(sorted_arr) else "✗"
        print(f"  {status} {arr} -> {sorted_arr}")

    print("\nMerge Sort (In-place):")
    for arr in test_cases:
        arr_copy = arr.copy()
        merge_sort_inplace(arr_copy)
        status = "✓" if is_sorted(arr_copy) else "✗"
        print(f"  {status} {arr} -> {arr_copy}")
