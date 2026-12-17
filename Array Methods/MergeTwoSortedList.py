# LeetCode 21: Merge Two Sorted Lists
# Author: Mohnish Rawat

"""
Problem Description:
You are given the heads of two sorted linked lists,
list1 and list2.

Merge the two lists into one sorted linked list.

The merged list must contain all the original nodes,
with their links rearranged so that the values are
in non-decreasing order.

Return the head of the merged linked list.

Example 1:
Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]

Example 2:
Input: list1 = [], list2 = []
Output: []

Example 3:
Input: list1 = [], list2 = [0]
Output: [0]
"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:

        # Create a dummy node to simplify merging
        dummy = ListNode(0)

        # Temp pointer tracks the last node of merged list
        temp = dummy

        # Continue until one of the linked lists becomes empty
        while list1 and list2:

            # If list1 value is smaller or equal,
            # attach the current node of list1
            if list1.val <= list2.val:

                temp.next = list1

                # Move list1 pointer to the next node
                list1 = list1.next

            else:

                # Attach the current node of list2
                temp.next = list2

                # Move list2 pointer to the next node
                list2 = list2.next

            # Move temp to the last attached node
            temp = temp.next

        # If list1 still contains nodes,
        # attach the remaining nodes
        if list1:
            temp.next = list1

        # Otherwise attach remaining nodes of list2
        else:
            temp.next = list2

        # Return the head of the merged linked list
        # Skip the dummy node
        return dummy.next


# Approach: Two Pointer Technique
#
# 1. Create a dummy node to initialize the merged list.
#
