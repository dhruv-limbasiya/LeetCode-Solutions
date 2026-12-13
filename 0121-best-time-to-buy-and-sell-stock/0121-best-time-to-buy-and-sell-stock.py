class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy_price = prices[0]
        max_profit = 0

        for i in prices:
            if i < buy_price:
                buy_price = i
            else:
                profit = i - buy_price
                max_profit = max(profit, max_profit)
        
        return max_profit