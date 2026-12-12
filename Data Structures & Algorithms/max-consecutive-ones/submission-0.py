class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # u need smthg to count the 1's and check if its more than last time
        # count , max-count= max(count,max_count)
        count = 0
        max_count = 0
        for one in range(len(nums)):
            if nums[one] == 1: 
                count+=1
            if nums[one] == 0:
                # should break streak so count resets to 0
                count = 0
            max_count= max(count,max_count)
        return max_count