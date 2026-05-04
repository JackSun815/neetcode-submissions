class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = dict()
        for s in strs:  # FIX 1: 's' is the string itself, not index
            x = tuple(sorted(s))  # FIX 2: sort 's' not 'strs[i]'
                                   # FIX 3: convert to tuple (dict keys must be hashable)
            if x in res:  # FIX 4: check 'res' not 'dict'
                res[x].append(s)
            else:
                res[x] = [s]
        return list(res.values())