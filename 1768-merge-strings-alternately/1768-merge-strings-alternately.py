class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        r=""
        i=0
        j=0
        while i<len(word1) or j<len(word2):
            if i<len(word1):
                r+=word1[i]
                i+=1
            if j<len(word2):
                r+=word2[j]
                j+=1
        return r