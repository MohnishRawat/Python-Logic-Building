# LeetCode 58: Length of Last Word
# Author: Mohnish Rawat

class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """

        # Remove leading and trailing spaces
        st = s.strip()

        # Split the string into words
        st2 = st.split(" ")

        # Return the length of the last word
        return len(st2[-1])


# Example
# s = "Hello World"
# Output: 5
