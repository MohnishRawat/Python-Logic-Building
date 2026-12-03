# ------------------------------------------------------------
# Program: Run Length Encoding
# Author: Mohnish Rawat
# Description:
#   This program performs Run Length Encoding (RLE) on a string.
#
#   Features:
#     - Counts consecutive occurrences of characters
#     - Compresses the string by storing character and count
#     - Returns the encoded string
#
#   Example:
#       Input  : aaabbcc
#       Output : a3b2c2
# ------------------------------------------------------------

# ------------------------------------------------------------
# Step 1: Define the encoding function
# ------------------------------------------------------------
def encode(st):

    # --------------------------------------------------------
    # Step 2: Initialize variables
    # --------------------------------------------------------
    i = 0
    result = ""

    # --------------------------------------------------------
    # Step 3: Traverse the string
    # --------------------------------------------------------
    while i < len(st):

        cnt = 1
        j = i + 1

        # ----------------------------------------------------
        # Step 4: Count consecutive occurrences
        # ----------------------------------------------------
        while j < len(st) and st[i] == st[j]:
            cnt += 1
            j += 1

        # ----------------------------------------------------
        # Step 5: Append character and count
        # ----------------------------------------------------
        result += st[i] + str(cnt)

        # ----------------------------------------------------
        # Step 6: Move to the next different character
        # ----------------------------------------------------
        i = j

    # --------------------------------------------------------
    # Step 7: Return the encoded string
    # --------------------------------------------------------
    return result


# ------------------------------------------------------------
# Step 8: Take input from user
# -------------------------------------------
st = input("Enter a string: ")

# ------------------------------------------------------------
# Step 9: Call the function and display result
# ------------------------------------------------------------
encoded_string = encode(st)

print("Encoded String :", encoded_string)
