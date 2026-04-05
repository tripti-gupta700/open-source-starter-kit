# Problem: Palindrome Check
# Difficulty: Easy
# Approach: Two Pointers / String Manipulation (Regex)
# Time Complexity: O(n) where n is string length
# Space Complexity: O(n) for the cleaned string
#
# Problem Statement:
# Determine if a string is a palindrome, ignoring case, spaces, and punctuation.
# Example: "Race car" -> True

import re

def is_palindrome(s):
    """
    Checks if a string is a palindrome after removing non-alphanumeric
    characters and converting to lowercase.
    """
    # Use regex to keep only alphanumeric characters and convert to lowercase
    clean_s = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
    
    # Check if the cleaned string is equal to its reverse
    return clean_s == clean_s[::-1]

# ---- Test Cases ----
if __name__ == "__main__":
    test_cases = [
        ("racecar", True),
        ("Race car", True),
        ("A man, a plan, a canal: Panama", True),
        ("No 'x' in Nixon", True),
        ("hello", False),
        ("12321", True),
        ("12345", False)
    ]
    
    print("=== Palindrome Checker Test Results ===")
    for text, expected in test_cases:
        result = is_palindrome(text)
        status = "PASS" if result == expected else "FAIL"
        print(f"Input: '{text}' | Expected: {expected} | Result: {result} | {status}")
