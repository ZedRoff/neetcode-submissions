class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        k1 = 0
        while k1 < len(s):
            if s[k1] == '(' or s[k1] == '[' or s[k1] == '{':
                stack.append(s[k1])
            if s[k1] == ')':
                if len(stack) == 0:
                    return False
                elt = stack.pop()
                if not elt == '(':
                    return False
            if s[k1] == ']':
                if len(stack) == 0:
                    return False
                elt = stack.pop()
                if not elt == '[':
                    return False
            if s[k1] == '}':
                if len(stack) == 0:
                    return False
                elt = stack.pop()
                if not elt == '{':
                    return False
                
            k1 += 1
        return len(stack) == 0