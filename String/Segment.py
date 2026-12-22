# LeetCode 434: Number of Segments in a String
# Author: Mohnish Rawat

"""
Problem Description:
Given a string s, return the number of segments in the string.

A segment is defined as a contiguous sequence of
non-space characters.

The string may contain leading spaces, trailing spaces,
or multiple consecutive spaces.

Example 1:
Input: s = "Hello, my name is John"
Output: 5

Example 2:
Input: s = "Hello"
Output: 1

Example 3:
Input: s = "   "
Output: 0

Example 4:
Input: s = "Hello   World"
Output: 2
"""


class Solution:
    def countSegments(self, s: str) -> int:

        # Check if the input string is empty
        if len(s) == 0:
            return 0

        # Split the string into segments
        # split() automatically handles multiple spaces
        # and ignores leading and trailing spaces
        ls = s.split()

        # Return the total number of segments
        return len(ls)


# Approach: String Splitting
#
# 1. Check whether the input string is empty.
#
# 2. If the string is empty, return 0.
#
# 3. Use split() to divide the string into segments.
#
# 4. split() removes unnecessary whitespace
#    and does not create empty segments.
#
# 5. Store the resulting segments in a list named ls.
#
# 6. Use len(ls) to count the number of segments.
#
# 7. Return the total count.


# Time Complexity: O(n)
#
# n = Length of the input string.
#
# The split() function traverses the string
# to identify and extract segments.


# Space Complexity: O(n)
#
# The split() function creates a new list
# containing the extracted segments.
#
# The total space required is proportional
# to the length of the input string.


# Example
#
# Input:
# s = "Hello, my name is John"
#
# Step 1: Check the string length
#
# len(s) = 22
#
# Since the string is not empty,
# continue to the next step.
#
# Step 2: Split the string
#
# ls = s.split()
#
# ls = ["Hello,", "my", "name", "is", "John"]
#
# Step 3: Count the segments
#
# len(ls) = 5
#
# Output:
# 5


# Edge Cases
#
# Input: s = ""
# Output: 0
#
# Input: s = "   "
# Output: 0
#
# Input: s = "Hello"
# Output: 1
#
# Input: s = "Hello   World"
# Output: 2
