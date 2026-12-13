#
# @lc app=leetcode id=414 lang=python3
#
# [414] Third Maximum Number
#
# https://leetcode.com/problems/third-maximum-number/description/
#
# algorithms
# Easy (40.84%)
# Likes:    3721
# Dislikes: 3675
# Total Accepted:    963.9K
# Total Submissions: 2.4M
# Testcase Example:  '[3,2,1]'
#
# You are given an integer array nums.
# 
# Return the third distinct maximum number in this array. If the third maximum
# does not exist, return the maximum number.
# 
# 
# Example 1:
# 
# 
# Input: nums = [3,2,1]
# Output: 1
# Explanation:
# The first distinct maximum is 3.
# The second distinct maximum is 2.
# The third distinct maximum is 1.
# 
# 
# Example 2:
# 
# 
# Input: nums = [1,2]
# Output: 2
# Explanation:
# The first distinct maximum is 2.
# The second distinct maximum is 1.
# The third distinct maximum does not exist, so the maximum (2) is returned
# instead.
# 
# 
# Example 3:
# 
# 
# Input: nums = [2,2,3,1]
# Output: 1
# Explanation:
# The first distinct maximum is 3.
# The second distinct maximum is 2 (both 2's are counted together since they
# have the same value).
# The third distinct maximum is 1.
# 
# 
# 
# Constraints:
# 
# 
# 1 <= nums.length <= 10^4
# -2^31 <= nums[i] <= 2^31 - 1
# 
# 
# 
# Follow up: Can you find an O(n) solution?
#

# @lc code=start
import math


class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        arr = [float("-inf")] * 3
        for num in nums:
            for i in range(len(arr)):
                if num > arr[i]:
                    for j in range(len(arr)-1, i, -1):
                        arr[j] = arr[j-1]
                    arr[i] = num
                    break
                elif num == arr[i]:
                    break
        return arr[0] if math.isinf(arr[-1]) else arr[-1]

        
# @lc code=end

