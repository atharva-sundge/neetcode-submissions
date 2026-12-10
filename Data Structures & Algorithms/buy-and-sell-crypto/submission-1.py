class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min = float('inf')
        max = 0
        for p in prices:
            if p - min > max:
                max = p - min
            if p < min:
                min = p

        return max
        