class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        s=0
        m={}
        for i in nums:
            m[i]=m.get(i,0)+1
        for i in nums:
            if m[i]==1:
                s+=i
        return s