class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 
        res = dict()
        for l in s:
            if l not in res:
                res[l] = 1
            else:
                res[l]+=1
        for y in t:
            if y in res:
                res[y] -= 1
                if res[y] < 0:
                    return False
        for x in res.values():
            if x != 0:
                return False
     
        return True
            
