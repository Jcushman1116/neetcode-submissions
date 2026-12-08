class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curr_profit = 0 
        for i in range(len(prices)): 
            buy = prices[i]
            for j in range(i+1, len(prices)): 
                sell = prices[j]
                new_profit = max(curr_profit, sell - buy)
                if new_profit > curr_profit: 
                    curr_profit = new_profit
        return curr_profit        
            

