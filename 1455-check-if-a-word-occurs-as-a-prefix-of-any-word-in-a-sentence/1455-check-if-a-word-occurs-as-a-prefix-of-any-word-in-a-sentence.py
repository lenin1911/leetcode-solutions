class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        s=sentence.split()
        for i,x in enumerate(s):
            if x.startswith(searchWord):
                return i+1
        return -1

#enumerate is used to get both index and value