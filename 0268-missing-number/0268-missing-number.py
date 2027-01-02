class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        c=n*(n+1)//2
        a=0
        for i in nums:
            a+=i
        return c-a