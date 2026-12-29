class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for string in strs:
            anagram=tuple(sorted(collections.Counter(string).items()))
            if anagram not in res:
                res[anagram] = [string]
            else:
                res[anagram] += [string]
        return list(res.values())
        