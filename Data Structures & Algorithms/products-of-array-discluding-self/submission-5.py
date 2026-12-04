class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = []
        prefix = []
        suffix = []
        q1 = 1
        q2 = 1
        suffix = [0 for _ in range(len(nums))]
        for i in range(len(nums)):
            q1*=nums[i]
            q2*=nums[len(nums)-1-i]
            prefix.append(q1)
            suffix[len(nums)-1-i]=q2
        res = []
        for i in range(0,len(nums)):
            if i==0:
                res.append(suffix[i+1])
            elif i == len(nums)-1:
                res.append(prefix[i-1])
            else:
                res.append(prefix[i-1]*suffix[i+1])
        return res