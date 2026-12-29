class Solution:
    def sortVowels(self, s: str) -> str:
        a=sorted([i for i in s if i in "aeiouAEIOU"])
        s=list(s)
        j=0
        for i in range(len(s)):
            if s[i] in "aeiouAEIOU":
                s[i]=a[j]
                j+=1
        return "".join(s)