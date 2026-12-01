class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        middle = (left + right) // 2
        while left <= right:
            val = nums[middle]
            if val < target:
                left=middle+1
            elif val == target:
                return middle
            else:
                right=middle-1
            middle = (left + right) // 2
        return -1