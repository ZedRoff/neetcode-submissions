
class Solution:
    def isHappy(self, n: int) -> bool:
        seen = {}
        w = self.sumSquare(n)
        while w != 1:
            if w in seen:
                return False
            seen[w] = 1
            w = self.sumSquare(w)
        return True
    def sumSquare(self,n):
        w=n
        r = 0
        s=0
        while not w==0:
            c = w % 10
            s+=c**2
            w=w//10

        return s

