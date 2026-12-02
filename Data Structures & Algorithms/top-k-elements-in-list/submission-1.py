class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for i in range(len(nums)):
            if not nums[i] in d:
                d[nums[i]] = 1
            else:
                d[nums[i]] += 1
        l = list(sorted(d.items(), key=lambda x: x[1], reverse=True),)
        q = []
        for i in range(k):
            q.append(l[i][0])
        return q