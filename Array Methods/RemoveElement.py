# ------------------------------------------------------------
# Program: Remove Element from Array
# Author: Mohnish Rawat
# Description:
#   Remove all occurrences of a given value from the array
#   using the two-pointer technique.
#
#   Features:
#     - Uses two pointers (start and end)
#     - Swaps unwanted elements to the end
#     - Returns the count of remaining elements
#     - Modifies the array in-place
# ------------------------------------------------------------

# ------------------------------------------------------------
# Input
# ------------------------------------------------------------
nums = [3, 2, 2, 3]
val = 3

# ------------------------------------------------------------
# Step 1: Initialize two pointers
# ------------------------------------------------------------
i = 0
j = len(nums) - 1

# ------------------------------------------------------------
# Step 2: Move all occurrences of val to the end
# ------------------------------------------------------------
while i <= j:

    if nums[i] == val:
        nums[i], nums[j] = nums[j], nums[i]
        j -= 1

    else:
        i += 1

# ------------------------------------------------------------
# Step 3: Count valid elements
# ------------------------------------------------------------
k = j + 1

# ------------------------------------------------------------
# Step 4: Display result
# ------------------------------------------------------------
print("Array :", nums)
print("Number of valid elements :", k)
