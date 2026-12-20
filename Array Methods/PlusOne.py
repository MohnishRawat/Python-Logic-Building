# LeetCode 66: Plus One
# Author: Mohnish Rawat

"""
Problem Description:
You are given a large integer represented as an integer array
'digits', where each digits[i] represents a digit of the integer.

The digits are ordered from most significant to least significant
(left to right).

The integer does not contain any leading zeros.

Increment the large integer by one and return the resulting
array of digits.

Example 1:
Input: digits = [1,2,3]
Output: [1,2,4]

Example 2:
Input: digits = [4,3,2,1]
Output: [4,3,2,2]

Example 3:
Input: digits = [9]
Output: [1,0]
"""


class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:

        # Initialize num to store the complete integer
        num = 0

        # Calculate the highest power of 10
        power = len(digits) - 1

        # Traverse each digit in the array
        for i in digits:

            # Calculate the place value of the current digit
            mod = 10 ** power

            # Multiply digit by its place value and add to num
            num += i * mod

            # Decrease power for the next digit
            power -= 1

        # Increment the complete integer by one
        num += 1

        # Convert the integer into a string,
        # then convert each character back into an integer
        # and return the resulting list
        return [int(i) for i in str(num)]


# Approach: Mathematical Conversion
#
# 1. Initialize num = 0.
#
# 2. Calculate the initial power of 10 using
#    len(digits) - 1.
#
# 3. Traverse the digits array from left to right.
#
# 4. Multiply each digit by its corresponding
#    power of 10.
#
# 5. Add the calculated value to num.
#
# 6. After converting the complete array into
#    an integer, increment num by 1.
#
# 7. Convert the updated integer into a string.
#
# 8. Use list comprehension to convert each
#    character into an integer.
#
# 9. Return the resulting list of digits.


# Time Complexity: O(n²)
# The repeated construction of large powers of 10 and
# arbitrary-precision integer arithmetic can require
# quadratic total work as the number of digits grows.


# Space Complexity: O(n)
# The complete integer, string representation,
# and resulting list require space proportional
# to the number of digits.


# Example
#
# Input:
# digits = [1,2,9]
#
# Step 
