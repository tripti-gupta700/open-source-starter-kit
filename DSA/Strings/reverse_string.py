# Problem: Reverse a String
# Difficulty: Easy (Beginner)
# Approach: Two-pointer technique OR built-in methods
# Time Complexity: O(n)
# Space Complexity: O(1) for two-pointer, O(n) for new string
#
# Problem Statement:
# Given a string, reverse it and return the reversed string.
# Example: "hello" -> "olleh"

def reverse_string_two_pointer(s):
    """
    Two-pointer approach: swap characters from both ends.
    Most efficient approach.
    """
    chars = list(s)
    left, right = 0, len(chars) - 1

    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1

    return ''.join(chars)


def reverse_string_builtin(s):
    """
    Using Python's built-in slicing to reverse.
    Simple and readable.
    """
    return s[::-1]


def reverse_string_recursive(s):
    """
    Recursive approach: reverse string recursively.
    """
    if len(s) == 0:
        return s
    return reverse_string_recursive(s[1:]) + s[0]


# ---- Test Cases ----
if __name__ == "__main__":
    test_strings = ["hello", "world", "a", "", "12345"]

    print("Two-Pointer Approach:")
    for test in test_strings:
        print(f"  {test} -> {reverse_string_two_pointer(test)}")

    print("\nBuilt-in Slicing:")
    for test in test_strings:
        print(f"  {test} -> {reverse_string_builtin(test)}")

    print("\nRecursive Approach:")
    for test in test_strings:
        print(f"  {test} -> {reverse_string_recursive(test)}")
