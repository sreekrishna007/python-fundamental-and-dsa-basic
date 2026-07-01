# ## day 1 two sum 
# from typing import List

# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         num_map = {}
#         for i, num in enumerate(nums):
#             complement = target - num
#             if complement in num_map:
#                 return [num_map[complement], i]
#             num_map[num] = i
# # ## 2 Palindrome
# class Solution:
#     def isPalindrome(self, x: int) -> bool:
#         if x < 0:
#             return False

#         original = x
#         reverse = 0

#         while x > 0:
#             digit = x % 10
#             reverse = reverse * 10 + digit
#             x //= 10

#         return original == reverse
            
# ## 3 lengthOfLongestSubstring            
# class Solution(object):
#     def lengthOfLongestSubstring(self, s):
#         """
#         :type s: str
#         :rtype: int
#         """
#         seen= set()
#         left=0
#         max_len=0
#         for right in range(len(s)):
#             while s[right] in seen:
#                 seen.remove(s[left])
#                 left+=1
#             seen.add(s[right])
#             max_len=max(max_len, right - left +1)
#         return max_len