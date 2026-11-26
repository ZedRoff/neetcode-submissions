class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        d = {}
        for elt in s:
            d[elt] = 1 + d.get(elt, 0)
        for elt in t:
            if d.get(elt, 0) == 0:
                return False 
            d[elt] = d[elt] - 1
            
        return True