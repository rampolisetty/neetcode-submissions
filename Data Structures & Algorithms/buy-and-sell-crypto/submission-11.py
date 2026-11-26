class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy_l = 0
        sell_r = 1
        max_p = 0

        while sell_r < len(prices):
            if prices[sell_r] > prices[buy_l]:
                max_p = max(max_p, prices[sell_r] - prices[buy_l])
            else:
                buy_l = sell_r
            sell_r += 1
        return max_p