class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        d = {')':'(', ']':'[','}':'{'}
        for k1 in range(len(s)):
            q = s[k1]
            if q in d.values():
                stack.append(q)
            if q in d.keys():
                if len(stack) == 0:
                    return False
                elt = stack.pop()
                if not elt == d[q]:
                    return False      
        return len(stack) == 0