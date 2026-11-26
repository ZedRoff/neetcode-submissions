class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dic = {}
        for elt in nums:
            if not elt in dic:
                dic[elt] = 1
            else:
                return True 
        return False

