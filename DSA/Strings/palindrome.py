# Problem: Check if a string is a palindrome
# A palindrome reads the same forwards and backwards
# Example: "racecar" -> True, "hello" -> False

def is_palindrome(s):
    s = s.lower()  # make it case-insensitive
    return s == s[::-1]  # compare string with its reverse

# Test cases
print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False
print(is_palindrome("Madam"))    # True