class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        s=set()
        nums.sort()
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                k=j+1
                l=len(nums)-1
                while k<l:
                    t=nums[i]+nums[j]+nums[k]+nums[l]
                    if t==target:
                        s.add((nums[i],nums[j],nums[k],nums[l]))
                        k+=1
                        l-=1
                    elif t<target:
                        k+=1
                    else:
                        l-=1
                
        return [list(x) for x in s]
