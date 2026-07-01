## 1 Finding the Best Day to Buy and Sell Stock
# class Solution:
#     def maxProfit(self, prices):
#         left = 0  # Buy
#         right = 1  # Sell
#         max_profit = 0
#         while right < len(prices):
#             current_profit = prices[right] - prices[left]
#             if prices[left] < prices[right]:
#                 max_profit = max(current_profit, max_profit)
#             else:
#                 left = right
#             right += 1
#         return max_profit
    
# ## 2 removeDuplicate
# class Solution(object):
#     def removeDuplicates(self, nums):
#         left=0
#         right=0
#         n=len(nums)

#         while right<n:
#             if nums[left]!=nums[right]:
#                 left+=1
#                 nums[left]=nums[right]
            
#             else:
#                 right+=1
#         return left+1

# ## 3  groupAnagrams
# class Solution:
#     def groupAnagrams(self, strs):
#         anagram_map = defaultdict(list)
        
#         for word in strs:
#             sorted_word = ''.join(sorted(word))
#             anagram_map[sorted_word].append(word)
        
#         return list(anagram_map.values())