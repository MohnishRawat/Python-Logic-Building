# LeetCode 169: Majority Element
# Author: Mohnish Rawat

"""
Problem Description:
Given an array nums of size n, return the majority element.

The majority element is the element that appears more than ⌊n / 2⌋ times.
You may assume that the majority element always exists in the array.

Example:
Input:  nums = [2, 2, 1, 1, 1, 2, 2]
Output: 2

Explanation:
The element 2 appears 4 times out of 7 elements (4 > 7 // 2 = 3),
so it is the majority element.
"""

class Solution:
    # Define the method taking a list of integers and returning the majority integer
    def majorityElement(self, nums: list[int]) -> int:

        # Initialize an empty dictionary to store each element's frequency
        d = {}

        # Loop through every index of nums from 0 to len(nums) - 1
        for i in range(len(nums)):
            # Increment the count of nums[i] in d (defaulting to 0 if not yet seen)
            d[nums[i]] = d.get(nums[i], 0) + 1

        # Print the frequency dictionary for debugging/inspection
        print(d)

        # Sort (element, frequency) pairs by frequency (x[1]) in descending order
        res = sorted(d.items(), key=lambda x: x[1], reverse=True)

        # Return the element (index 0) from the highest-frequency pair (index 0)
        return res[0][0]


# Time Complexity: O(n log k)
# Counting takes O(n), and sorting k unique elements takes O(k log k)
# (at most O(n log n) in the worst case).

# Space Complexity: O(k)
# Extra space is used for the frequency dictionary d and sorted list res
# (at most O(n) in the worst case).


# Example
# Input:
# nums = [2, 2, 1, 1, 1, 2, 2]

# Output:
# 2
