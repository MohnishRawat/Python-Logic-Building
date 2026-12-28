# ============================================================
# Problem: 118. Pascal's Triangle
# Platform: LeetCode
# Difficulty: Easy
# Topic: Array, Dynamic Programming
# ============================================================

# Problem Description:
# Given an integer numRows, return the first numRows
# of Pascal's Triangle.
#
# In Pascal's Triangle:
# 1. Every row starts and ends with 1.
# 2. Each middle element is the sum of the two
#    elements directly above it.
#
# Example:
# Input: numRows = 5
# Output: [[1], [1,1], [1,2,1], [1,3,3,1], [1,4,6,4,1]]


class Solution:
    def generate(self, numRows: int) -> list[list[int]]:

        # Initialize Pascal's Triangle with the first row
        ls = [[1]]

        # Generate the remaining rows
        for i in range(1, numRows):

            # Get the previous row
            prev = ls[-1]

            # Every row starts with 1
            curr = [1]

            # Calculate middle elements using the previous row
            for j in range(1, len(prev)):
                curr.append(prev[j - 1] + prev[j])

            # Every row ends with 1
            curr.append(1)

            # Add the completed row to the triangle
            ls.append(curr)

        # Return the complete Pascal's Triangle
        return ls


# ============================================================
# Time Complexity: O(numRows^2)
# Space Complexity: O(numRows^2)
# ============================================================
