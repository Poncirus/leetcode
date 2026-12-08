#
# @lc app=leetcode id=61 lang=python3
#
# [61] Rotate List
#
# https://leetcode.com/problems/rotate-list/description/
#
# algorithms
# Medium (43.65%)
# Likes:    11782
# Dislikes: 1572
# Total Accepted:    1.9M
# Total Submissions: 4.4M
# Testcase Example:  '[1,2,3,4,5]\n2'
#
# Given the head of a linked list, rotate the list to the right by k places.
# 
# 
# Example 1:
# 
# 
# Input: head = [1,2,3,4,5], k = 2
# Output: [4,5,1,2,3]
# 
# 
# Example 2:
# 
# 
# Input: head = [0,1,2], k = 4
# Output: [2,0,1]
# 
# 
# 
# Constraints:
# 
# 
# The number of nodes in the list is in the range [0, 500].
# -100 <= Node.val <= 100
# 0 <= k <= 2 * 10^9
# 
# 
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head, k):
        if head is None or head.next is None:
            return head

        length = 1
        temp = head

        # Calculate length and find last node
        while temp.next:
            length += 1
            temp = temp.next

        # Reduce k to the required range
        k = k % length

        if k == 0:
            return head

        # Make the list circular
        temp.next = head

        # Find the new last node
        steps = length - k

        while steps > 0:
            temp = temp.next
            steps -= 1

        # Update head and break the circle
        head = temp.next
        temp.next = None

        return head
        
# @lc code=end

