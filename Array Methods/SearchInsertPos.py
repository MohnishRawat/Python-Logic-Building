# LeetCode 35: Search Insert Position
# Author: Mohnish Rawat

"""
Problem Description:
Given a sorted array of distinct integers and a target value,
return the index if the target is found.

If the target is not found, return the index where it would be
inserted in order.

You must write an algorithm with O(log n) runtime complexity.

Example 1:
Input: nums = [1,3,5,6], target = 5
Output: 2

Example 2:
Input: nums = [1,3,5,6], target = 2
Output: 1

Example 3:
Input: nums = [1,3,5,6], target = 7
Output: 4
"""

class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """

        # Initialize start and end pointers
        s = 0
        e = len(nums) - 1

        # Binary Search
        while(s <= e):

            # Find middle index
            mid = (s + e) // 2

            # Target found
            if nums[mid] == target:
                return mid

            # Search in right half
            elif nums[mid] < target:
                s = mid + 1

            # Search in left half
            else:
                e = mid - 1

        # If target is not found,
        # 's' will be the correct insertion position
        return s


# Approach:
# 1. Use Binary Search on the sorted array.
# 2. Compare target with the middle element.
# 3. If target is found, return its index.
# 4. If target is greater, search the right half.
# 5. If target is smaller, search the left half.
# 6. When the loop ends, 's' points to the position
#    where the target should be inserted.


# Time Complexity: O(log n)
# Binary Search halves the search space in each iteration.

# Space Complexity: O(1)
# No extra space is used.


# Example
# Input:
# nums = [1,3,5,6]
# target = 2

# Output:
# 1

# Explanation:
# Target 2 is not present in the array.
# It should be inserted at index 1 to maintain sorted order.
