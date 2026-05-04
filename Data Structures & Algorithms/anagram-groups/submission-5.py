class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = dict()
        for s in strs:
            x = tuple(sorted(s))
            if x in res:
                res[x].append(s)
            else:
                res[x] = [s]
        return list(res.values())