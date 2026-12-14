#
# @lc app=leetcode id=387 lang=python3
#
# [387] First Unique Character in a String
#
# https://leetcode.com/problems/first-unique-character-in-a-string/description/
#
# algorithms
# Easy (66.72%)
# Likes:    10150
# Dislikes: 355
# Total Accepted:    2.7M
# Total Submissions: 4M
# Testcase Example:  '"leetcode"'
#
# Given a string s, find the first non-repeating character in it and return its
# index. If it does not exist, return -1.
# 
# 
# Example 1:
# 
# 
# Input: s = "leetcode"
# 
# Output: 0
# 
# Explanation:
# 
# The character 'l' at index 0 is the first character that does not occur at
# any other index.
# 
# 
# Example 2:
# 
# 
# Input: s = "loveleetcode"
# 
# Output: 2
# 
# 
# Example 3:
# 
# 
# Input: s = "aabb"
# 
# Output: -1
# 
# 
# 
# Constraints:
# 
# 
# 1 <= s.length <= 10^5
# s consists of only lowercase English letters.
# 
# 
#

# @lc code=start
class Solution:
    def firstUniqChar(self, s: str) -> int:
        counter = {}
        index = {}
        for i, c in enumerate(s):
            counter[c] = counter.get(c, 0) + 1
            if c not in index:
                index[c] = i

        for c in counter:
            if counter[c] == 1:
                return index[c]
        return -1
        
# @lc code=end

