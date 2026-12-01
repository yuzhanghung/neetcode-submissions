class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        
        res = 0
        
        for n in nums_set:
            total = 1
            if n - 1 not in nums_set:
                while n + 1 in nums_set:
                    total += 1
                    n = n + 1
            
            res = max(total, res)
        
        return res

