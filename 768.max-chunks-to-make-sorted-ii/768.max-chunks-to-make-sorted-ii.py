#
# @lc app=leetcode id=768 lang=python3
#
# [768] Max Chunks To Make Sorted II
#
# https://leetcode.com/problems/max-chunks-to-make-sorted-ii/description/
#
# algorithms
# Hard (55.26%)
# Likes:    2027
# Dislikes: 63
# Total Accepted:    93.3K
# Total Submissions: 168.8K
# Testcase Example:  '[5,4,3,2,1]'
#
# You are given an integer array arr.
# 
# We split arr into some number of chunks (i.e., partitions), and individually
# sort each chunk. After concatenating them, the result should equal the sorted
# array.
# 
# Return the largest number of chunks we can make to sort the array.
# 
# 
# Example 1:
# 
# 
# Input: arr = [5,4,3,2,1]
# Output: 1
# Explanation:
# Splitting into two or more chunks will not return the required result.
# For example, splitting into [5, 4], [3, 2, 1] will result in [4, 5, 1, 2, 3],
# which isn't sorted.
# 
# 
# Example 2:
# 
# 
# Input: arr = [2,1,3,4,4]
# Output: 4
# Explanation:
# We can split into two chunks, such as [2, 1], [3, 4, 4].
# However, splitting into [2, 1], [3], [4], [4] is the highest number of chunks
# possible.
# 
# 
# 
# Constraints:
# 
# 
# 1 <= arr.length <= 2000
# 0 <= arr[i] <= 10^8
# 
# 
#

# @lc code=start
class Solution:
    def maxChunksToSorted(self, arr):
        res, c1, c2 = 0, collections.Counter(), collections.Counter()
        for a, b in zip(arr, sorted(arr)):
            c1[a] += 1
            c2[b] += 1
            res += c1 == c2
        return res
        
# @lc code=end

