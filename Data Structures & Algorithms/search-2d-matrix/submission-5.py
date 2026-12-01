class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        k = 0
        while k < len(matrix):
            if matrix[k][0] < target and matrix[k][len(matrix[k])-1] > target:
                left = 0
                right = len(matrix[k])-1
                while left <= right:
                    middle = (left + right) // 2
                    val = matrix[k][middle]
                    if val < target:
                        left=middle+1
                    elif val == target:
                        return True
                    else:
                        right = middle-1 
                return False
               
            elif matrix[k][0] == target:
                return True
            elif matrix[k][len(matrix[k])-1] == target:
                return True
            else:
                k+=1
        return False