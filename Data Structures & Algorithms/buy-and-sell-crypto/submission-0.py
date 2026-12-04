class Solution:
    def maxProfit(self, prices: List[int]) -> int: 
        if prices == []: 
            return 0 

        profit = 0

        for i in range(len(prices)): 
            if max(prices[i:]) - prices[i]  > profit: 
                profit = max(prices[i:])- prices[i] 
        
        return profit
            