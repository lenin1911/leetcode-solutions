class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        l=[]
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        for i in d:
            if d[i]>1:
                l.append(i)
        return l