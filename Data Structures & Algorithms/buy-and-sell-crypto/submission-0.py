class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        leftLowest = []
        for price in prices:
            if not leftLowest:
                leftLowest.append(price)
            else:
                leftLowest.append(min(price,leftLowest[-1]))
        for i in range(len(prices)):
            res = max(prices[i]-leftLowest[i],res)
        return res