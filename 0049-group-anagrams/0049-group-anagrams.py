class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d={}
        for i in strs:
            l=''.join(sorted(i))
            if l not in d:
                d[l]=[]
            d[l].append(i)
        return list(d.values())