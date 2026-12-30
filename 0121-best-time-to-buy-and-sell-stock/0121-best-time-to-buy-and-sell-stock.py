class Solution(object):
    def maxProfit(self, prices):
        cp, profit = prices[0], 0
        for i in range(1, len(prices)):
            if prices[i] < cp:
                cp = prices[i] # get the minimum cost price for a stock
            elif prices[i] - cp > profit:
                profit = prices[i] - cp
        return profit       