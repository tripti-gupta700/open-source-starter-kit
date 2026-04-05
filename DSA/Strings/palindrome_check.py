# Problem: Palindrome Check
# Difficulty: Easy (Beginner)
# Approach: Two-pointer / Compare with reverse
# Time Complexity: O(n)
# Space Complexity: O(1) for two-pointer, O(n) for reverse approach
#
# Problem Statement:
# Given a string, check if it is a palindrome (reads same forwards and backwards).
# Note: Ignore spaces, punctuation, and case.
# Example: "A man, a plan, a canal: Panama" -> True

def is_palindrome_two_pointer(s):
    """
    Two-pointer approach: compare characters from both ends.
    Ignores non-alphanumeric characters.
    """
    # Clean: keep only alphanumeric, convert to lowercase
    cleaned = ''.join(char.lower() for char in s if char.isalnum())

    left, right = 0, len(cleaned) - 1

    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1

    return True


def is_palindrome_reverse(s):
    """
    Compare string with its reverse.
    Simple and clean.
    """
    cleaned = ''.join(char.lower() for char in s if char.isalnum())
    return cleaned == cleaned[::-1]


def is_palindrome_recursive(s):
    """
    Recursive approach: check first and last characters match.
    """
    cleaned = ''.join(char.lower() for char in s if char.isalnum())

    def helper(left, right):
        if left >= right:
            return True
        if cleaned[left] != cleaned[right]:
            return False
        return helper(left + 1, right - 1)

    return helper(0, len(cleaned) - 1)


# ---- Test Cases ----
if __name__ == "__main__":
    test_cases = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        ("hello", False),
        ("racecar", True),
        ("", True),
        ("a", True),
        ("Madam", True),
    ]

    print("Two-Pointer Approach:")
    for s, expected in test_cases:
        result = is_palindrome_two_pointer(s)
        status = "✓" if result == expected else "✗"
        print(f"  {status} '{s}' -> {result}")

    print("\nReverse Approach:")
    for s, expected in test_cases:
        result = is_palindrome_reverse(s)
        status = "✓" if result == expected else "✗"
        print(f"  {status} '{s}' -> {result}")

    print("\nRecursive Approach:")
    for s, expected in test_cases:
        result = is_palindrome_recursive(s)
        status = "✓" if result == expected else "✗"
        print(f"  {status} '{s}' -> {result}")
