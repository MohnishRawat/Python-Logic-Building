# ============================================================
# Problem: 405. Convert a Number to Hexadecimal
# Platform: LeetCode
# Difficulty: Easy
# Topic: Math, Bit Manipulation
# ============================================================

# Problem Description:
# Given a 32-bit signed integer num, return its hexadecimal
# representation as a string.
#
# Rules:
# 1. Use lowercase letters (a-f) for hexadecimal digits.
# 2. Negative numbers use two's complement representation.
# 3. Do not include leading zeros.
# 4. Do not use built-in hexadecimal conversion functions.
#
# Example 1:
# Input: num = 26
# Output: "1a"
#
# Example 2:
# Input: num = -1
# Output: "ffffffff"
#
# Example 3:
# Input: num = 0
# Output: "0"
# ============================================================


class Solution:
    def toHex(self, num: int) -> str:

        # Step 1: Handle the special case when num is 0
        if num == 0:
            return "0"

        # Step 2: Convert negative numbers into their
        # 32-bit unsigned two's complement representation
        if num < 0:
            num += 2**32

        # Step 3: Store hexadecimal characters (0-9 and a-f)
        h = "0123456789abcdef"

        # Step 4: Create a list to store hexadecimal digits
        r = []

        # Step 5: Convert decimal number to hexadecimal
        while num:

            # Extract the last 4 bits using bitwise AND
            # 15 = 1111 in binary
            # This gives a value between 0 and 15
            r.append(h[num & 15])

            # Remove the last hexadecimal digit
            # by dividing the number by 16
            num //= 16

        # Step 6: Reverse the digits because they were
        # collected from right to left
        return "".join(r[::-1])


# ============================================================
# Time Complexity: O(1)
# A 32-bit integer requires at most 8 hexadecimal digits.
#
# Space Complexity: O(1)
# The result list stores at most 8 hexadecimal characters.
# ============================================================
