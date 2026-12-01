class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top = 0
        bottom = len(matrix)-1
        while top <= bottom:
            mid = (top+bottom) // 2
            if matrix[mid][0] <= target and matrix[mid][-1] >= target:
                left = 0
                right = len(matrix[mid])-1
                while left <= right:
                    middle = (left + right) // 2
                    val = matrix[mid][middle]
                    if val < target:
                        left=middle+1
                    elif val == target:
                        return True
                    else:
                        right = middle-1 
                return False
            elif matrix[mid][0] >= target:
                bottom = mid-1
            else:
                top = mid+1
           
        return False