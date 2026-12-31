class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        nums.sort()
        a=max(nums)
        b=min(nums)
        l=[]
        for i in range(b,a):
            if i not in nums:
                l.append(i)
        return l