# LeetCode 11: Container With Most Water
# Author: Mohnish Rawat

"""
Problem Description:
Given an integer array height of length n, where each element represents
the height of a vertical line drawn at index i.

Find two lines that together with the x-axis form a container such that
the container contains the maximum amount of water.

Return the maximum amount of water a container can store.

Example:
Input:  [1,8,6,2,5,4,8,3,7]
Output: 49

Explanation:
The line at index 1 (height = 8) and the line at index 8 (height = 7)
form a container with:
width = 8 - 1 = 7
height = min(8, 7) = 7

Area = 7 × 7 = 49
"""

class Solution:
    def maxArea(self, height: list[int]) -> int:

        # Left pointer
        s = 0

        # Right pointer
        e = len(height) - 1

        # Stores maximum area found so far
        mx = 0

        # Continue until pointers meet
        while(s < e):

            # Calculate current container area
            area = min(height[s], height[e]) * (e - s)

            # Update maximum area if current area is larger
            mx = max(mx, area)

            # Move the pointer having smaller height
            # because the smaller wall limits the area
            if height[s] < height[e]:
                s += 1
            else:
                e -= 1

        # Return maximum water that can be stored
        return mx


# Time Complexity: O(n)
# Each pointer moves at most n times.

# Space Complexity: O(1)
# No extra space is used.


# Example
# Input:
# height = [1,8,6,2,5,4,8,3,7]

# Output:
# 49
