class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d_g = {}
        
        for elt in strs:
            q = "".join(sorted(elt))
            if not(q in d_g):
                d_g[q] = [elt]
            else:
                d_g[q].append(elt)
      
        return list(d_g.values())