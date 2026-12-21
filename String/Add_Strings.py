# LeetCode 415: Add Strings
# Author: Mohnish Rawat

"""
Problem Description:
Given two non-negative integers, num1 and num2,
represented as strings, return their sum as a string.

You must solve the problem without using any built-in
library for handling large integers (such as BigInteger).

You must also not convert the entire input strings
directly into integers.

Example 1:
Input: num1 = "11", num2 = "123"
Output: "134"

Example 2:
Input: num1 = "456", num2 = "77"
Output: "533"

Example 3:
Input: num1 = "0", num2 = "0"
Output: "0"
"""


class Solution:
    def addStrings(self, num1: str, num2: str) -> str:

        # Initialize pointers at the last digit of both strings
        i = len(num1) - 1
        j = len(num2) - 1

        # Initialize carry to handle sums greater than 9
        carry = 0

        # List to store the resulting digits
        result = []

        # Continue until all digits and carry are processed
        while(i >= 0 or j >= 0 or carry):

            # Extract the current digit from num1
            # If no digits remain, use 0
            n1 = int(num1[i]) if i >= 0 else 0

            # Extract the current digit from num2
            # If no digits remain, use 0
            n2 = int(num2[j]) if j >= 0 else 0

            # Add both digits along with the previous carry
            total = n1 + n2 + carry

            # Store the last digit of the sum
            result.append(str(total % 10))

            # Calculate carry for the next iteration
            carry = total // 10

            # Move both pointers to the previous digits
            i -= 1
            j -= 1

        # Reverse the result because digits were added
        # from right to left

        # Join all digits into a string and return
        return "".join(result[::-1])


# Approach: Two Pointers + Carry Addition
#
# 1. Initialize two pointers at the last index
#    of num1 and num2.
#
# 2. Initialize carry = 0 and an empty result list.
#
# 3. Traverse both strings from right to left.
#
# 4. Extract individual digits from both strings.
#    If one string is exhausted, consider its digit as 0.
#
# 5. Calculate the sum of both digits and carry.
#
# 6. Use total % 10 to get the current result digit.
#
# 7. Append the result digit to the result list.
#
# 8. Use total // 10 to calculate the new carry.
#
# 9. Move both pointers one position backward.
#
# 10. Continue until all digits and the final carry
#     have been processed.
#
# 11. Reverse the result list and join its elements
#     to form the final string.
#
# 12. Return the resulting string.


# Time Complexity: O(max(n, m))
#
# n = Length of num1
# m = Length of num2
#
# We traverse both strings from right to left.
# Each digit is processed only once.
# Reversing and joining the result also take linear time.


# Space Complexity: O(max(n, m))
#
# The result list stores at most max(n, m) + 1 digits.
# Extra space is required for the final string.


# Example
#
# Input:
# num1 = "456"
# num2 = "77"
#
# Step 1: Start from the last digits
#
# 6 + 7 + 0 = 13
# Result digit = 3
# Carry = 1
#
# Step 2: Move to the previous digits
#
# 5 + 7 + 1 = 13
# Result digit = 3
# Carry = 1
#
# Step 3: Process the remaining digit
#
# 4 + 0 + 1 = 5
# Result digit = 5
# Carry = 0
#
# Step 4: Result list
#
# result = ["3", "3", "5"]
#
# Step 5: Reverse the result
#
# result[::-1] = ["5", "3", "3"]
#
# Step 6: Join the digits
#
# "".join(result[::-1]) = "533"
#
# Output:
# "533"
