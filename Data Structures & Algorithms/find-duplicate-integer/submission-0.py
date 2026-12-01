class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        seen = {}
        for i in range(len(nums)):
            if not nums[i] in seen:
                seen[nums[i]] = 1
            else:
                return nums[i]
        return -1