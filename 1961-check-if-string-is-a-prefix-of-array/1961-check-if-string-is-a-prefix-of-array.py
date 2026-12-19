class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        c=""
        for i in words:
            c+=i
            if len(c)>len(s):
                return False
            if c==s:
                return True
        return False