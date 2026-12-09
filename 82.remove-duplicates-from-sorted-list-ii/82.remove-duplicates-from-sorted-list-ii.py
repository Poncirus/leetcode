#
# @lc app=leetcode id=82 lang=python3
#
# [82] Remove Duplicates from Sorted List II
#
# https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/description/
#
# algorithms
# Medium (52.94%)
# Likes:    9893
# Dislikes: 291
# Total Accepted:    1.2M
# Total Submissions: 2.3M
# Testcase Example:  '[1,2,3,3,4,4,5]'
#
# You are given the head of a sorted linked list.
# 
# Delete all nodes that have duplicate numbers, leaving only distinct numbers
# from the original list.
# 
# Return the linked list sorted as well.
# 
# 
# Example 1:
# 
# 
# Input: head = [1,2,3,3,4,4,5]
# Output: [1,2,5]
# 
# 
# Example 2:
# 
# 
# Input: head = [1,1,1,2,3]
# Output: [2,3]
# 
# 
# 
# Constraints:
# 
# 
# The number of nodes in the list is in the range [0, 300].
# -100 <= Node.val <= 100
# The list is guaranteed to be sorted in ascending order.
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
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        prev = ListNode(next=head)
        p = prev
        while p is not None:
            if p.next is not None and p.next.next is not None and p.next.next.val == p.next.val:
                q = p.next.next.next
                while q is not None and q.val == p.next.val:
                    q = q.next
                p.next = q
            else:
                p = p.next
        return prev.next
                
        
# @lc code=end

