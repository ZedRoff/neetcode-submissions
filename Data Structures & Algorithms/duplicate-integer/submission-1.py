class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set() 
        for elt in nums:
            if elt in seen:
                return True
            seen.add(elt)
        return False

'''
- set() : better than dict if only 1's inside
- better truthy first
'''