class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L, R = 0, len(nums) - 1

        while L <= R:
            M = (L + R) // 2

            if target == nums[M]:
                return M
            
            if nums[L] <= nums[M]:
                if target < nums[L] or target > nums[M]:
                    L = M + 1
                else:
                    R = M - 1
            else:
                if target > nums[R] or target < nums[M]:
                    R = M - 1
                else:
                    L = M + 1
        
        return -1
                