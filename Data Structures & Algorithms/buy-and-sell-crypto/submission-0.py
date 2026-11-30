#[10,1,5,6,7,1]
#[10,50,1,5,4]
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = 1
        maxProfit = 0

        while(right<len(prices) and left<right):
            if(prices[left]<prices[right]):
                profit = prices[right] - prices[left]
                maxProfit = max(profit,maxProfit)
                right+=1
            else:
                left = right
                right+=1

        return maxProfit
