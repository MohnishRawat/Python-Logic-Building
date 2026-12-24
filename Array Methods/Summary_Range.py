# ============================================================
# Problem: 228. Summary Ranges
# Platform: LeetCode
# Difficulty: Easy
# Topic: Array, Two Pointers
# ============================================================

# Problem Description:
# Given a sorted array of unique integers, return the smallest
# sorted list of ranges that cover all the numbers in the array.
#
# A range [a, b] represents all consecutive integers from a to b.
#
# If a range contains multiple numbers, represent it as "a->b".
# If a range contains only one number, represent it as "a".
#
# Example 1:
# Input: nums = [0, 1, 2, 4, 5, 7]
# Output: ["0->2", "4->5", "7"]
#
# Example 2:
# Input: nums = [0, 2, 3, 4, 6, 8, 9]
# Output: ["0", "2->4", "6", "8->9"]
#
# ============================================================
# Approach: Two Pointers
# ============================================================
#
# 1. Initialize an empty list to store the resulting ranges.
# 2. Use pointer i to mark the starting index of a range.
# 3. Use pointer j to find the ending index of that range.
# 4. Move j forward while consecutive numbers are found.
# 5. If i == j, the range contains only one number.
# 6. Otherwise, create a range in the format "start->end".
# 7. Update i to j + 1 to process the next range.
# 8. Return the list of ranges.
#
# ============================================================

class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:

        # List to store the final ranges
        ls = []

        # Initialize two pointers
        i = 0
        j = 0

        # Continue until all elements are processed
        while i < len(nums):

            # Start checking consecutive numbers from index i
            j = i

            # Move j forward while the next number is consecutive
            while j + 1 < len(nums) and nums[j] + 1 == nums[j + 1]:
                j += 1

            # If both pointers are equal, only one number exists
            if i == j:
                ls.append(str(nums[i]))

            else:
                # Create a range from the starting to ending number
                s = str(nums[i]) + "->" + str(nums[j])
                ls.append(s)

            # Move i to the next unprocessed element
            i = j + 1

        # Return the final list of ranges
        return ls


# ============================================================
# Time Complexity: O(n)
# Each element is visited at most once.
#
# Auxiliary Space Complexity: O(1)
# Only two pointers and temporary variables are used,
# excluding the output list.
# ============================================================
