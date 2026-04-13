def bubble_sort(arr):
    # Guard clause for empty or single element array
    if len(arr) <= 1:
        return arr

    n = len(arr)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Test cases
print(bubble_sort([]))        # Expected: []
print(bubble_sort([5]))       # Expected: [5]
print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))  # Expected: [11, 12, 22, 25, 34, 64, 90]