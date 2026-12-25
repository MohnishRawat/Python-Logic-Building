# ============================================================
# Problem: 819. Most Common Word
# Platform: LeetCode
# Difficulty: Easy
# Topic: Strings, Hash Map
# ============================================================

# Problem Description:
# Given a string paragraph and a list of banned words,
# return the most frequently occurring word that is not banned.
#
# Rules:
# 1. Words are case-insensitive.
# 2. Ignore punctuation marks.
# 3. Do not count banned words.
# 4. The answer is guaranteed to be unique.
#
# Example:
# Input:
# paragraph = "Bob hit a ball, the hit BALL flew far after it was hit."
# banned = ["hit"]
#
# Output: "ball"
#
# Explanation:
# "hit" appears 3 times but is banned.
# "ball" appears 2 times, making it the most common
# non-banned word.
# ============================================================


class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:

        # Step 1: Convert the paragraph to lowercase
        # This ensures "Ball" and "ball" are treated equally.
        paragraph = paragraph.lower()

        # Step 2: Replace punctuation marks with spaces
        # This separates words correctly.
        for ch in "!?',;.":
            paragraph = paragraph.replace(ch, " ")

        # Step 3: Split the paragraph into individual words
        ls = paragraph.split()

        # Step 4: Create a dictionary to store word frequencies
        freq = {}

        # Step 5: Count occurrences of non-banned words
        for word in ls:

            # Ignore words present in the banned list
            if word not in banned:

                # Increase the word count by 1
                # If the word is new, start its count from 0
                freq[word] = freq.get(word, 0) + 1

        # Step 6: Return the word with the highest frequency
        return max(freq, key=freq.get)


# ============================================================
# Time Complexity: O(n + w*b)
# n = length of paragraph
# w = number of words
# b = number of banned words
#
# Space Complexity: O(n)
# Stores the processed words and frequency dictionary.
# ============================================================
