class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        a=nums[0]
        b=nums[0]
        m=nums[0]
        for i in range(1,len(nums)):
            if nums[i]<0:
                a,b=b,a
            a=max(nums[i],nums[i]*a)
            b=min(nums[i],nums[i]*b)
            m=max(m,a)
        return m