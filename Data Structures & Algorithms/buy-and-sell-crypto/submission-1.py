class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        for i in range(len(prices)-1):
            c = prices[i]
            n = prices[i+1]
            if c >= n:
                continue 
            else:
                price = max(prices[i:])
                if maxP < (price - c):
                    maxP = price - c
        return maxP


        