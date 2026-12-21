class Solution:
    def maxArea(self, height: list[int]) -> int:
        m=0
        i=0
        j=len(height)-1
        while i<j:
            m=max(m,(j-i) * min(height[j],height[i]))
            if height[i]<height[j]:
                i+=1
            else:
                j-=1
        return m
