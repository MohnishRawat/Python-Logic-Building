# ------------------------------------------------------------
# Program: Two Sum Problem
# Author: Mohnish Rawat
# Description:
#   This program finds two numbers in a list whose sum
#   is equal to the given target value.
#
#   Features:
#     - Takes list elements as input from the user
#     - Takes target value as input
#     - Uses nested loops to find a valid pair
#     - Returns the indices of the two numbers
# ------------------------------------------------------------

# ------------------------------------------------------------
# Step 1: Take input list from user
# ------------------------------------------------------------
nums = list(map(int, input("Enter list elements separated by space: ").split()))

# ------------------------------------------------------------
# Step 2: Take target value from user
# ------------------------------------------------------------
target = int(input("Enter target value: "))

# ------------------------------------------------------------
# Step 3: Define function to find indices
# ------------------------------------------------------------
def twoSum(nums, target):

    length = len(nums)

    # --------------------------------------------------------
    # Step 4: Check all possible pairs
    # --------------------------------------------------------
    for i in range(0, length):

        for j in range(i + 1, length):

            # ------------------------------------------------
            # Step 5: Check if pair sum equals target
            # ------------------------------------------------
            if nums[i] + nums[j] == target:

                return [i, j]

# ------------------------------------------------------------
# Step 6: Call function and display result
# ------------------------------------------------------------
result = twoSum(nums, target)

print("Indices :", result)
