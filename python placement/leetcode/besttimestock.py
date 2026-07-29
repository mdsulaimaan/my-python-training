prices=list(map(int,input("Enter the prices of stocks: ").split()))
def maxProfit(prices):
        buy = prices[0]
        profit = 0

        for p in prices:
            buy=min(buy,p)
            profit = max(profit, p - buy)
        
        return profit
print("Maximum profit is: ",maxProfit(prices))