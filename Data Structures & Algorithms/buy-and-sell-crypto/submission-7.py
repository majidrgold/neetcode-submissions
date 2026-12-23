class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # # sliding window
        # l, r = 0, 1
        # max_profit = 0

        # while r < len(prices):
        #     if prices[r] > prices[l]:
        #         max_profit = max(max_profit, prices[r] - prices[l])
        #     else:
        #         l += 1
        #     r += 1
   
        # return max_profit
        #. # O(n), 
        #
        min_price = float('inf')
        max_profit = 0

        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)
        
        return max_profit

        