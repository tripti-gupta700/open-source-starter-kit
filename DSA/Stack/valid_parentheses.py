# Problem: Valid Parentheses
# Difficulty: Intermediate
# Approach: Stack
# Time Complexity: O(n)
# Space Complexity: O(n)
#
# Problem Statement:
# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']',
# determine if the input string is valid.
# An input string is valid if:
# 1. Open brackets must be closed by the same type of brackets.
# 2. Open brackets must be closed in the correct order.
# 3. Every close bracket has a corresponding open bracket of the same type.

def is_valid(s: str) -> bool:
    """
    Checks if a string of parentheses is valid using a stack.
    """
    stack = []
    # Map closing brackets to their corresponding opening brackets
    mapping = {")": "(", "}": "{", "]": "["}

    for char in s:
        # If the character is a closing bracket
        if char in mapping:
            # Pop the top element if stack is not empty, else assign a dummy value
            top_element = stack.pop() if stack else '#'
            
            # If the mapping for the closing bracket doesn't match the popped element
            if mapping[char] != top_element:
                return False
        else:
            # It's an opening bracket, push it onto the stack
            stack.append(char)

    # If the stack is empty, all brackets were matched correctly
    return not stack

# ---- Test Cases ----
if __name__ == "__main__":
    test_cases = [
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([)]", False),
        ("{[]}", True),
        ("(", False),
        ("]", False)
    ]
    
    print("=== Valid Parentheses Test Results ===")
    for s, expected in test_cases:
        result = is_valid(s)
        status = "PASS" if result == expected else "FAIL"
        print(f"Input: '{s}' | Expected: {expected} | Result: {result} | {status}")
