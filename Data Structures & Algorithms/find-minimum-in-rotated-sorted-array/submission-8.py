class Solution:
    def findMin(self, nums: List[int]) -> int:
        L, R = 0, len(nums) - 1
        res = 0

        while L <= R:
            M = (L + R) // 2
            if nums[R] < nums[L]:
                if nums[M] < nums[R]:
                    res = nums[M]
                    R = M 
                else:
                    L = M + 1
            else:
                res = nums[L]
                break
        return res
