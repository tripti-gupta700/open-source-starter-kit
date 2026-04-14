def longest_substring(s):
    """
    Find the length of the longest substring without repeating characters.

    Approach:
    - Sliding window with a set
    - Expand window, shrink when duplicate found

    Example:
    Input: "abcabcbb"
    Output: 3

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    char_set = set()
    left = 0
    max_length = 0

    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)

    return max_length