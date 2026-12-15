class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        max_profit = 0
        flag = 0
        for i in range(len(prices)):
            buy_price = prices[i]
            for j in range(i+1,len(prices)):
                sell_price = prices[j]
                if buy_price > sell_price:
                    continue
                else:
                    profit = sell_price - buy_price
                while max_profit < profit:
                    max_profit = profit
                    flag = 1
        if(flag == 0):
            return 0
        else:
            return max_profit