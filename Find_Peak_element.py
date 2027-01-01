# LeetCode 162: Find Peak Element
# Author: Mohnish Rawat

"""
Problem Description:
A peak element is an element that is strictly greater than its neighbors.

Given a 0-indexed integer array nums, find a peak element, and return its index.
If the array contains multiple peaks, return the index to any of the peaks.

You may imagine that nums[-1] = nums[n] = -∞. In other words, an element
is always considered to be strictly greater than a neighbor that is outside
the array.

You must write an algorithm that runs in O(log n) time.

Example:
Input:  nums = [1, 2, 3, 1]
Output: 2

Explanation:
3 is a peak element and its index is 2 (nums[2] > nums[1] and nums[2] > nums[3]).
"""

class Solution:
    # Define the method taking a list of integers and returning a peak index
    def findPeakElement(self, nums: list[int]) -> int:

        # Left boundary of the binary search window
        left = 0

        # Right boundary of the binary search window
        right = len(nums) - 1

        # Narrow the search space until left and right converge on a peak
        while left < right:

            # Compute middle index without overflow (safe in Python; avoids (L+R)/2 float issues)
            mid = (left + right) // 2

            # If the slope is rising to the right, a peak must exist in (mid + 1, right)
            if nums[mid] < nums[mid + 1]:
                left = mid + 1

            # Otherwise, nums[mid] >= nums[mid + 1], so mid itself or a left neighbor can be a peak
            else:
                right = mid

        # When left == right, both point to a valid peak index
        return left


# Time Complexity: O(log n)
# Each iteration halves the search interval [left, right].

# Space Complexity: O(1)
# Only constant extra variables (left, right, mid) are used.


# Example
# Input:
# nums = [1, 2, 3, 1]

# Output:
# 2
