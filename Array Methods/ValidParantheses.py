# LeetCode 20: Valid Parentheses
# Author: Mohnish Rawat

"""
Problem Description:
Given a string s containing just the characters
'(', ')', '{', '}', '[' and ']',

determine if the input string is valid.

A string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every closing bracket has a corresponding opening bracket.

Example 1:
Input: s = "()"
Output: True

Example 2:
Input: s = "()[]{}"
Output: True

Example 3:
Input: s = "(]"
Output: False
"""

class Solution:
    def isValid(self, s: str) -> bool:

        # Create an empty stack to store opening brackets
        stack = []

        # Traverse each character in the string
        for c in s:

            # If opening bracket, push onto stack
            if c in "([{":
                stack.append(c)

            # If closing bracket
            else:

                # Check for invalid conditions:
                # 1. Stack is empty
                # 2. Closing bracket does not match top of stack
                if not stack or \
                   (c == ')' and stack[-1] != '(') or \
                   (c == '}' and stack[-1] != '{') or \
                   (c == ']' and stack[-1] != '['):

                    return False

                # Remove matching opening bracket
                stack.pop()

        # If stack is empty, all brackets matched correctly
        return not stack


# Approach:
# 1. Use a stack to store opening brackets.
# 2. Push opening brackets onto the stack.
# 3. For every closing bracket:
#    - Check if it matches the top of the stack.
#    - If not, return False.
# 4. After processing all characters,
#    return True only if the stack is empty.


# Time Complexity: O(n)
# Each character is pushed and popped at most once.

# Space Complexity: O(n)
# In the worst case, all characters are opening brackets.


# Example
# Input:
# s = "()[]{}"
#
# Output:
# True
