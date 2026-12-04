class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profits = [0] * len(prices)
        for i in range(len(prices)-1, -1, -1):
            max_profit = 0
            for j in range(i+1, len(prices)):
                if prices[j] < prices[i]:
                    continue
                elif prices[j] - prices[i] > max_profit:
                    max_profit = prices[j] - prices[i]
            profits[i] = max_profit
        print(profits)
        return max(profits)

                