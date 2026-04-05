# Problem: Password Strength Checker
# Difficulty: Beginner / Python Basics
# Approach: Regular Expression (re) and Boolean logic
# Time Complexity: O(n) where n is password length
# Space Complexity: O(1)
#
# Problem Statement:
# Build a script that takes a password as input and evaluates its strength
# based on character variety (lowercase, uppercase, numbers, symbols) and length.

import re

def check_password_strength(password):
    """
    Evaluates password strength based on specific criteria.
    - Length: Min 8 characters
    - Casing: Both lowercase and uppercase
    - Numbers: At least one digit
    - Special: At least one special character (!@#$%^&*)
    """
    
    # Initialize criteria flags
    is_long_enough = len(password) >= 8
    has_lowercase = any(c.islower() for c in password)
    has_uppercase = any(c.isupper() for c in password)
    has_number = any(c.isdigit() for c in password)
    has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))

    # Calculate Score
    criteria = [is_long_enough, has_lowercase, has_uppercase, has_number, has_special]
    score = sum(criteria)
    
    # Generate Feedback
    strength = ""
    feedback = []

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    # Specific advice for the user
    if not is_long_enough: 
        feedback.append("Increase length to at least 8 characters.")
    if not has_lowercase:
        feedback.append("Include lowercase letters.")
    if not has_uppercase:
        feedback.append("Include uppercase letters.")
    if not has_number:
        feedback.append("Include at least one number.")
    if not has_special:
        feedback.append("Include at least one special character (!@#$%^&*).")

    return strength, feedback

def main():
    print("=== Password Strength Checker ===")
    password = input("Enter a password to check: ").strip()
    
    if not password:
        print("Empty password. Please try again.")
        return

    strength, feedback = check_password_strength(password)
    
    print(f"\nPassword Strength: {strength}")
    if feedback:
        print("Suggestions for improvement:")
        for note in feedback:
            print(f"- {note}")
    else:
        print("Your password is very strong! Great job. 🎉")

# ---- Test Cases ----
if __name__ == "__main__":
    # If running as a module, you can test with:
    # print(check_password_strength("abc"))          # Expected: Weak
    # print(check_password_strength("Pass123!"))     # Expected: Strong
    main()
