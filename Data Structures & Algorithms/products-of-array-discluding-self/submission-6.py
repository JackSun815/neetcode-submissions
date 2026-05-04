class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        counter = 0
        for num in nums:
            if num == 0:
                counter += 1
                continue 
            product = product * num
        res = []
        for num in nums:
            if counter == 1:
                if num == 0:
                    res.append(product)
                else:
                    res.append(0)
            elif counter > 1:
                res.append(0)
            else:
                if num == 0: 
                    res.append(product)
                else:
                    res.append(product//num)
        
        return res
             