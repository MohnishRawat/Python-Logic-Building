# LeetCode 168: Excel Sheet Column Title
# Author: Mohnish Rawat

"""
Problem Description:
Given an integer columnNumber, return its corresponding
column title as it appears in an Excel sheet.

Excel columns follow a special base-26 numbering system.

For example:
A  -> 1
B  -> 2
C  -> 3
...
Z  -> 26
AA -> 27
AB -> 28
...
AZ -> 52
BA -> 53

Example 1:
Input: columnNumber = 1
Output: "A"

Example 2:
Input: columnNumber = 28
Output: "AB"

Example 3:
Input: columnNumber = 701
Output: "ZY"
"""


class Solution:
    def convertToTitle(self, columnNumber: int) -> str:

        # Create an empty list to store characters
        chars = []

        # Continue until columnNumber becomes 0
        while columnNumber > 0:

            # Subtract 1 because Excel columns are 1-indexed
            # A = 1, B = 2, ..., Z = 26
            # This converts the range to 0-25
            columnNumber -= 1

            # Find the remainder after division by 26
            # The remainder determines the current character
            remainder = columnNumber % 26

            # Convert remainder into an uppercase letter
            # ord("A") gives the Unicode value of A
            # chr() converts the calculated value into a character
            chars.append(chr(ord("A") + remainder))

            # Divide columnNumber by 26
            # Move to the next position in the column title
            columnNumber //= 26

        # Reverse the characters because they were
        # generated from right to left
        # Join them into a string and return
        return "".join(reversed(chars))


# Approach: Modified Base-26 Conversion
#
# 1. Initialize an empty list named chars.
#
# 2. Use a while loop until columnNumber becomes 0.
#
# 3. Subtract 1 from columnNumber because Excel
#    column numbering starts from 1 rather than 0.
#
# 4. Calculate columnNumber % 26 to find the
#    corresponding character position.
#
# 5. Use ord("A") + remainder to calculate
#    the Unicode value of the required character.
#
# 6. Use chr() to convert the Unicode value
#    into an uppercase alphabet character.
#
# 7. Append the character to the chars list.
#
# 8. Divide columnNumber by 26 using floor division.
#
# 9. Repeat until columnNumber becomes 0.
#
# 10. Reverse the characters because they were
#     generated from least significant to most significant.
#
# 11. Join all characters into a string.
#
# 12. Return the final Excel column title.


# Time Complexity: O(log26(n))
#
# n = Input columnNumber.
#
# In each iteration, columnNumber is divided by 26.
# Therefore, the number of iterations is logarithmic.


# Space Complexity: O(log26(n))
#
# The chars list stores the characters of
# the resulting Excel column title.
#
# The number of characters grows logarithmically
# with the input columnNumber.


# Example
#
# Input:
# columnNumber = 28
#
# Step 1:
#
# columnNumber = 28 - 1 = 27
#
# remainder = 27 % 26 = 1
#
# chr(ord("A") + 1) = "B"
#
# chars = ["B"]
#
# columnNumber = 27 // 26 = 1
#
# Step 2:
#
# columnNumber = 1 - 1 = 0
#
# remainder = 0 % 26 = 0
#
# chr(ord("A") + 0) = "A"
#
# chars = ["B", "A"]
#
# columnNumber = 0 // 26 = 0
#
# Step 3:
#
# The while loop terminates because columnNumber = 0.
#
# Step 4:
#
# Reverse the characters:
#
# reversed(chars) = ["A", "B"]
#
# Step 5:
#
# Join the characters:
#
# "".join(reversed(chars)) = "AB"
#
# Output:
# "AB"


# Edge Cases
#
# Input: columnNumber = 1
# Output: "A"
#
# Input: columnNumber = 26
# Output: "Z"
#
# Input: columnNumber = 27
# Output: "AA"
#
# Input: columnNumber = 52
# Output: "AZ"
#
# Input: columnNumber = 701
# Output: "ZY"
#
# Input: columnNumber = 702
# Output: "ZZ"
#
# Input: columnNumber = 703
# Output: "AAA"
