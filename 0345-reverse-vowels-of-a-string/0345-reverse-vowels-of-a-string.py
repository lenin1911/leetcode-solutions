class Solution:
    def reverseVowels(self, s: str) -> str:
        l=0
        r=len(s)-1
        a=list(s)
        while l<r:
            while l<r and not self.vowel(a[l]):
                l+=1
            while l<r and not self.vowel(a[r]):
                r-=1
            a[l],a[r]=a[r],a[l]
            l+=1
            r-=1
        return "".join(a)
    def vowel(self,s):
        return s in "aeiouAEIOU"
