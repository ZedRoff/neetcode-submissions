class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for elt in strs:
            s+='['+str(len(elt))+']'
            s+=elt
        return s
    def decode(self, s: str) -> List[str]:
        print(s)
        l = []
        q=""
        k1 = 0
        while k1 < len(s):
            if k1 + 2 < len(s) and k1 + 1 < len(s):
                n = ''
                k2=k1+1
                while s[k2] != ']':
                    n+=s[k2]
                    k2+=1
                for i in range(k1+2+len(n), k1 + 2 + len(n) + int(n)):
                    q+=s[i]
                l.append(q)
                q=""
                k1 += 2 + len(n) + int(n)
                
        return l