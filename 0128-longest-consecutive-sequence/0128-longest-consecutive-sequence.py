class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        n=set(nums)
        c=0
        for i in n:
            if i-1 not in n:
                j=i+1
                while j in n:
                    j+=1
                c=max(c,j-i)
        return c