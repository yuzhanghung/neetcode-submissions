class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        i, j = 0, len(matrix) - 1
        l = -1
        while i <= j:
            m = (i + j) // 2
            if target < matrix[m][0]:
                j = m - 1
            elif target > matrix[m][-1]:
                i = m + 1
            else:
                l = m
                break

        if l == -1:
            return False
        
        left = 0
        r = len(matrix[0]) - 1
        while left <= r:
            m = (left + r) // 2
            if target < matrix[l][m]:
                r = m - 1
            elif target > matrix[l][m]:
                left = m + 1
            else:
                return True

        return False
        