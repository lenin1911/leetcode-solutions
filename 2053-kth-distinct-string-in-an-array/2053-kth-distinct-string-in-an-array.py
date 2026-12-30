class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        r=""
        for i in arr:
            d[i]=d.get(i,0)+1
        j=0
        for i in d:
            if d[i]==1:
                r+=i
                j+=1
            if j==k:
                return i
        return ""