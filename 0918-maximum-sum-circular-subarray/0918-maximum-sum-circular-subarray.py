class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        a,b=nums[0],nums[0]
        c,d=nums[0],nums[0]
        s=sum(nums)
        for i in range(1,len(nums)):
            a=max(nums[i],nums[i]+a)
            b=max(b,a)
            c=min(nums[i],nums[i]+c)
            d=min(d,c)
        if b<0:
            return b
        return max(b,s-d)