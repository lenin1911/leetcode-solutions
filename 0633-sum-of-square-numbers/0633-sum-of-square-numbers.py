class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        i=0
        j=int(math.sqrt(c))
        if c==2:
            return True
        while i<=j:
            s=(i**2)+(j**2)
            if s==c:
                return True
            elif s<c:
                i+=1
            else:
                j-=1
        return False