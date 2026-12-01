class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])

        i, j = 0, ROWS - 1
        row = -1
        while i <= j:
            m = (i + j) // 2
            if target > matrix[m][-1]:
                i = m + 1
            elif target < matrix[m][0]:
                j = m - 1
            else:
                row = m
                break
        
        if row == -1:
            return False

        l = 0
        r = COLS - 1
        while l <= r:
            m = (l + r) // 2
            if target < matrix[row][m]:
                r = m - 1
            elif target > matrix[row][m]:
                l = m + 1
            else:
                return True
        
        return False