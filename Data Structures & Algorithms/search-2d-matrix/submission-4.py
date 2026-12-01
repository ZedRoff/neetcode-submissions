class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        k = 0
        while k < len(matrix):
            if matrix[k][0] < target and matrix[k][len(matrix[k])-1] > target:
                for i in range(len(matrix[k])):
                    if matrix[k][i] == target:
                        return True
                return False
            elif matrix[k][0] == target:
                return True
            elif matrix[k][len(matrix[k])-1] == target:
                return True
            else:
                k+=1
        return False