# LeetCode 28: Find the Index of the First Occurrence in a String
# Author: Mohnish Rawat

class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """

        n = len(needle)

        # Check every possible starting position
        for i in range(len(haystack) - n + 1):

            # Compare substring with needle
            if haystack[i:i + n] == needle:
                return i

        return -1


# Example
# haystack = "sadbutsad"
# needle = "sad"
# Output: 0
