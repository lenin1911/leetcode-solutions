class Solution:
    def firstUniqueFreq(self, nums: List[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        m={}
        for i in d:
            m[d[i]]=m.get(d[i],0)+1
        for i in nums:
            if m[d[i]]==1:
                return i
        return -1