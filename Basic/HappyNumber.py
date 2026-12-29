# ============================================================
# Problem: 202. Happy Number
# Platform: LeetCode
# Difficulty: Easy
# Topic: Math, Hash Table, Cycle Detection
# ============================================================

# Problem Description:
# A happy number is a positive integer defined by the following:
#
# 1. Start with any positive integer.
# 2. Replace the number with the sum of the squares of its digits.
# 3. Repeat the process until:
#    - The number becomes 1 (Happy Number).
#    - The number enters a repeating cycle (Not Happy).
#
# Return True if n is a happy number, otherwise False.
#
# Example 1:
# Input: n = 19
# Output: True
# Explanation:
# 1^2 + 9^2 = 82
# 8^2 + 2^2 = 68
# 6^2 + 8^2 = 100
# 1^2 + 0^2 + 0^2 = 1
#
# Example 2:
# Input: n = 2
# Output: False


class Solution:
    def isHappy(self, n: int) -> bool:

        # Helper function to calculate the sum of squares of digits
        def sum_of_squares(num: int) -> int:
            total = 0

            # Extract each digit and add its square
            while num > 0:
                digit = num % 10
                total += digit * digit
                num //= 10

            return total

        # Set to track previously encountered numbers
        # Helps detect an infinite repeating cycle
        seen = set()

        # Continue until n becomes 1 or a cycle is detected
        while n != 1 and n not in seen:

            # Store the current number
            seen.add(n)

            # Replace n with the sum of squares of its digits
            n = sum_of_squares(n)

        # Return True if the number is happy, otherwise False
        return n == 1


# ============================================================
# Time Complexity: O(log n) for positive integer input
# Space Complexity: O(log n) for the visited set
# ============================================================
