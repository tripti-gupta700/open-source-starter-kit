# Problem: Reverse a String
# Difficulty: Easy
# Approach: Slicing / Two Pointers
# Time Complexity: O(n) - We visit every character once
# Space Complexity: O(1) or O(n) depending on the approach
#
# Problem Statement:
# Write a function that takes a string and returns it backwards.
# For example, "hello" should become "olleh".

def reverse_string_simple(s: str) -> str:
    """
    Approach 1: The "Pythonic" Way (Slicing)
    
    Python has a really cool trick for strings. You can "slice" them.
    The syntax is [start : stop : step]. 
    If we use -1 as the step, it literally steps backwards through the string!
    """
    return s[::-1]

def reverse_string_manual(s: list) -> None:
    """
    Approach 2: The classic "Two Pointers" method
    
    Imagine you have a row of blocks. To reverse them:
    1. Point your left finger at the first block
    2. Point your right finger at the last block
    3. Swap them!
    4. Move both fingers towards the middle and repeat until they meet.
    
    Note: We use a list here because regular strings in Python can't be changed in-place.
    """
    left_finger = 0
    right_finger = len(s) - 1
    
    # Keep swapping until the fingers meet in the middle
    while left_finger < right_finger:
        # Swap the left and right characters
        temp = s[left_finger]
        s[left_finger] = s[right_finger]
        s[right_finger] = temp
        
        # Move the fingers towards each other
        left_finger += 1
        right_finger -= 1

# ---- Let's test our code! ----
if __name__ == "__main__":
    print("Testing Approach 1 (Slicing):")
    my_word = "hello"
    print(f"Original: {my_word} -> Reversed: {reverse_string_simple(my_word)}")
    
    print("\nTesting Approach 2 (Two Pointers):")
    # We turn the string into a list of characters first so we can modify it
    my_char_list = list("world")
    print(f"Original list: {my_char_list}")
    
    reverse_string_manual(my_char_list)
    print(f"Reversed list: {my_char_list}")
