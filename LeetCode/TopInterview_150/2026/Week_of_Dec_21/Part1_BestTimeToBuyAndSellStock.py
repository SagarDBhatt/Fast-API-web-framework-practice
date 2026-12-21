"""
You are given an array prices where prices[i] is the price of a given stock on the ith day.

You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.

 

Example 1:

Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.
Example 2:

Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transactions are done and the max profit = 0.
 

Constraints:

1 <= prices.length <= 105
0 <= prices[i] <= 104
"""

class SolutionBTTBSP1:
    def maxProfit(self, prices: list[int]) -> int:
        maxProfit = 0
        lowestPurchasePrice = 1000000000
        for i in range(len(prices)):
            if prices[i] < lowestPurchasePrice:
                lowestPurchasePrice = prices[i]
            else:
                if (prices[i] - lowestPurchasePrice) > maxProfit:
                    maxProfit = prices[i] - lowestPurchasePrice
        return maxProfit
        
        
        
        ## Improve the code to loop through one time to reduce time complexity to Big O(n).
        ## Each iteration find out smallestBuyPrice and HighestSellPrice. 
        # maxProfit = 0
        # lowestPurchasePrice = 1000000000
        # for i in range(len(prices)-1):
        #     if prices[i] < lowestPurchasePrice:
        #         lowestPurchasePrice = prices[i]
        #     else:
        #         continue
        #     for j in range(i+1, len(prices)):
        #         purchasePrice = prices[i]
        #         sellPrice = prices[j]
        #         profit = sellPrice - purchasePrice
        #         if profit > maxProfit:
        #             maxProfit = profit
        # return maxProfit

        
        ## Below solution solved 198/213 test cases and remaining failed with time limit error.
        
        # Need 2 loops: start with purchase price and check the max profit for each sell price. - Time complexity - Big O(n^2)
        # Return max profit. Sell can happen only future date after purchase. 
        # maxProfit = 0
        # for i in range(len(prices)-1):
        #     for j in range(i+1, len(prices)):
        #         purchasePrice = prices[i]
        #         sellPrice = prices[j]
        #         profit = sellPrice - purchasePrice
        #         if profit > maxProfit:
        #             maxProfit = profit
        # return maxProfit
        

if __name__ == "__main__":
    obj = SolutionBTTBSP1()
    prices = [7,1,5,3,6,4]
    # prices = [7,6,4,3,1]
    result = obj.maxProfit(prices=prices)
    print(result)