class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        d={}

        for i in nums:
            if i%2==0:
                d[i]=d.get(i,0)+1
        if len(d)==0:
            return -1
        m=max(d.values())
        a=float('inf')
        for i in d:
            if d[i]==m:
                a=min(a,i)
        return a