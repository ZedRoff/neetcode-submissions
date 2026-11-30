class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0
        k1 = 0
        k2 = 1
        m = 0
        while k2 < len(prices):
            s =  prices[k2] - prices[k1]
            print("{} : {}".format(k1,k2))
            if s < 0:
                k1=k2
                k2+=1
            elif s > m:
                m=s
                k2 += 1
            else:
                k2 += 1
        return m