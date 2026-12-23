class Solution:
    def numSubseq(self, nums: list[int], target: int) -> int:
        nums.sort()
        i=0
        j=len(nums)-1
        a=0
        mod=10**9+7
        while i<=j:
            if nums[i]+nums[j]<=target:
                a+=pow(2,j-i,mod)
                i+=1
            else:
                j-=1
        return a%mod