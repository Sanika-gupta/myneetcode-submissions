class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 2 pointer left is buy day right is sell day
        left = 0
        right = left + 1
        # prof = prices[right] - prices[left]
        prof=0
        while(right < len(prices)):
            if(prices[right] < prices[left]):
                left = right
            curr_prof = prices[right] - prices[left]
            right+=1
            if curr_prof > prof:
                prof = max(curr_prof,prof)

        return prof

