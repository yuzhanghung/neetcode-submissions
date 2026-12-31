class Solution:
    def findMin(self, nums: List[int]) -> int:
        L, R = 0, len(nums) - 1

        while L <= R:
            M = (L + R) // 2

            if nums[L] > nums[R]:
                if nums[L] <= nums[M]:
                    L = M + 1
                if nums[M] < nums[R]:
                    R = M
            else:
                break
        return nums[L]
        

        