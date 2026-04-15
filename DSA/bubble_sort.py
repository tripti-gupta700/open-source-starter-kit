"""
Bubble Sort Implementation
Time Complexity: O(n^2)
Space Complexity: O(1)

Bubble Sort repeatedly swaps adjacent elements if they are in the wrong order.
"""

def bubble_sort(arr):
    n = len(arr)
    
    for i in range(n):
        # Flag to check if swapping happens
        swapped = False
        
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # If no swaps, array is already sorted
        if not swapped:
            break
    
    return arr


# Example usage
if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    print("Sorted array:", bubble_sort(arr))