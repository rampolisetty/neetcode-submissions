class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        max_p = 0

        for r in range(1, len(prices)):
            if prices[r] > prices[l]:
                p = prices[r] - prices[l]
                max_p = max(max_p, p)
            else:
                # Found a less price
                l = r
        return max_p            

