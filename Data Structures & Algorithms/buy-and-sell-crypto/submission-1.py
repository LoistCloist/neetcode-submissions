class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min = prices[0]
        max = 0
        for i in prices:
            if i < min:
                min = i
            if i - min > max:
                max = i - min
        return max
            
            
