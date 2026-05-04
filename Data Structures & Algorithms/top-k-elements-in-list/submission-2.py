class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = dict()
        for num in nums:
            if num in res:
                res[num]+=1 
            else:
                res[num] = 1
        sorted_items = sorted(res.items(), key = lambda x:x[1],reverse=True)
        return [num for num, freq in sorted_items[:k]]