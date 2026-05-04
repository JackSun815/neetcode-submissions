class Solution:
    def isValid(self, s: str) -> bool:
        # Use a stack to track the brackets: last in, first out 
        par = { ")" : "(", "]" : "[", "}" : "{" }
        res = []
        if len(s)%2==1:
            return False 
        for string in s:
            if string in par:
                if res and res[-1] == par[string]:
                    res.pop()
                else:
                    return False
            else:
                res.append(string)
        
        return True if not res else False 




    