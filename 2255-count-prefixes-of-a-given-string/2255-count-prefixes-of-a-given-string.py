class Solution:
    def countPrefixes(self, words: list[str], s: str) -> int:
        j=0
        for i in words:
            if s.startswith(i):
                j+=1
        return j