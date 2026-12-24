class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        l=[]
        for i in s:
            if i==y:
                l.append(i)
        for i in s:
            if i!=x and i!=y:
                l.append(i)
        for i in s:
            if i==x:
                l.append(i)
        return "".join(l)   