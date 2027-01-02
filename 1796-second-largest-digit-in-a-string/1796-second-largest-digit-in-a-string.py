class Solution:
    def secondHighest(self, s: str) -> int:
        m1=-1
        m2=-1
        for i in s:
            if i.isdigit():
                n=int(i)
                if n > m1:
                    m2=m1
                    m1=n
                elif n>m2 and n!=m1:
                    m2=n
        return m2