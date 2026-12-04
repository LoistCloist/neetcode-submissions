class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Naive solution: linear search
        col = -1
        for i in range(len(matrix)):
            if matrix[i][0] == target:
                return True
            elif matrix[i][0] > target:
                col = i - 1
                break
        for i in range(len(matrix[col])):
            if matrix[col][i] == target:
                return True
        return False