#
# @lc app=leetcode id=1 lang=python3
#
# [1] Two Sum
#
# https://leetcode.com/problems/two-sum/description/
#
# algorithms
# Easy (58.20%)
# Likes:    71549
# Dislikes: 2688
# Total Accepted:    24.4M
# Total Submissions: 41.9M
# Testcase Example:  '[2,7,11,15]\n9'
#
# You are given an array of integers nums and an integer target, return indices
# of the two numbers such that they add up to target.
# 
# You may assume that each input would have exactly one solution, and you may
# not use the same element twice.
# 
# You can return the answer in any order.
# 
# 
# Example 1:
# 
# Input: nums = [2,7,11,15], target = 9
# 
# Output: [0,1]
# 
# Explanation:
# 
# The sum of nums[0] and nums[1] is 2 + 7 = 9, which equals the target.
# Therefore, the indices [0, 1] are returned.
# 
# Example 2:
# 
# Input: nums = [3,2,4], target = 6
# 
# Output: [1,2]
# 
# Explanation:
# 
# The sum of nums[1] and nums[2] is 2 + 4 = 6, which equals the target.
# Therefore, the indices [1, 2] are returned.
# 
# Example 3:
# 
# Input: nums = [3,3], target = 6
# 
# Output: [0,1]
# 
# Explanation:
# 
# The sum of nums[0] and nums[1] is 3 + 3 = 6, which equals the target.
# Therefore, the indices [0, 1] are returned.
# 
# 
# Constraints:
# 
# 
# 2 <= nums.length <= 10^4
# -10^9 <= nums[i] <= 10^9
# -10^9 <= target <= 10^9
# Only one valid answer exists.
# 
# 
# 
# Follow-up: Can you come up with an algorithm that is less than O(n^2) time
# complexity?
#

# @lc code=start
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        nums_index = {nums[i]: i for i in range(len(nums))}
        for i, num in enumerate(nums):
            j = nums_index.get(target - num)
            if j is not None and i != j:
                return sorted([i, j])
        return []
            
        
# @lc code=end

