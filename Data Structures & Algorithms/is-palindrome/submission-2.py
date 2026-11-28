class Solution:
    def isAlpha(self, s):
        res = ord(s)
        return 0 <= ord(s) - ord('A') <= 25 or 0 <= ord(s) - ord('a') <= 25 or 0 <= ord(s) - ord('0') <= 9
    def isPalindrome(self, s: str) -> bool:
        k1 = 0
        k2 = len(s) - 1
        s=s.lower()
        while k1 <= k2:
            if not self.isAlpha(s[k1]):
                k1 += 1
            elif not self.isAlpha(s[k2]):
                k2-= 1
            else:
                if not s[k1] == s[k2]:
                    return False
                k1+=1
                k2-=1
        return True