# ============================================================
# Problem: 704. Binary Search
# Platform: LeetCode
# Difficulty: Easy
# Topic: Array, Binary Search
# ============================================================

# Problem Description:
# Given a sorted array of integers nums and a target value,
# return the index of the target if it exists.
# Otherwise, return -1.
#
# The algorithm must have O(log n) time complexity.
#
# Example 1:
# Input: nums = [-1, 0, 3, 5, 9, 12], target = 9
# Output: 4
#
# Example 2:
# Input: nums = [-1, 0, 3, 5, 9, 12], target = 2
# Output: -1


class Solution:
    def search(self, nums: list[int], target: int) -> int:

        # Initialize start and end pointers
        s = 0
        e = len(nums) - 1

        # Continue searching while the search range is valid
        while s <= e:

            # Calculate the middle index
            mid = (s + e) // 2

            # Target found
            if nums[mid] == target:
                return mid

            # Search in the left half
            elif nums[mid] > target:
                e = mid - 1

            # Search in the right half
            else:
                s = mid + 1

        # Target not found
        return -1


# ============================================================
# Time Complexity: O(log n)
# Space Complexity: O(1)
# ============================================================
