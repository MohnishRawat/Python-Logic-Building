# LeetCode 412: Fizz Buzz
# Author: Mohnish Rawat

"""
Problem Description:
Given an integer n, return a string array answer (1-indexed) where:
- answer[i] == "FizzBuzz" if i is divisible by 3 and 5.
- answer[i] == "Fizz" if i is divisible by 3.
- answer[i] == "Buzz" if i is divisible by 5.
- answer[i] == i (as a string) if none of the above conditions are true.

Example:
Input:  n = 15
Output: ["1","2","Fizz","4","Buzz","Fizz","7","8","Fizz","Buzz","11","Fizz","13","14","FizzBuzz"]

Explanation:
3, 6, 9, 12 are divisible by 3 -> "Fizz"
5, 10 are divisible by 5 -> "Buzz"
15 is divisible by both 3 and 5 -> "FizzBuzz"
All other numbers are converted directly to strings.
"""

class Solution:
    # Define the method taking an integer n and returning a list of strings
    def fizzBuzz(self, n: int) -> list[str]:

        # Initialize an empty list to store the output strings
        ans = []

        # Iterate through numbers from 1 to n (inclusive)
        for i in range(1, n + 1):

            # Check divisibility by both 3 and 5 first
            # (otherwise it would match the single 3 or 5 condition early)
            if i % 3 == 0 and i % 5 == 0:
                ans.append("FizzBuzz")

            # Check if divisible by 3 only
            elif i % 3 == 0:
                ans.append("Fizz")

            # Check if divisible by 5 only
            elif i % 5 == 0:
                ans.append("Buzz")

            # If not divisible by 3 or 5, append the number as a string
            else:
                ans.append(str(i))

        # Return the completed FizzBuzz list
        return ans


# Time Complexity: O(n)
# The loop runs exactly n times, performing constant-time checks each iteration.

# Space Complexity: O(n)
# The output list ans stores n strings (O(1) auxiliary space excluding output).


# Example
# Input:
# n = 15

# Output:
# ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"]
