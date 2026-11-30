class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        k1 = 0
        k2 = 1
        d = {}
        d[s[k1]] = 1
        m = 0
        while k2 < len(s):
            if not(s[k2] in d):
                if k2 - k1 > m:
                    m = k2 - k1
                d[s[k2]] = 1
                k2 += 1
            else:
                while not(s[k1] == s[k2]):
                    del d[s[k1]]
                    k1 += 1
                if k1 < len(s):
                    del d[s[k1]]
                    k1 += 1
                
        return m+1