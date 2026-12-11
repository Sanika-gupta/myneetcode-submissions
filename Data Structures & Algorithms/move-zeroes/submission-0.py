class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # two pointers -> think move all nonzeros to left of arr
        l = 0
        for r in range(len(nums)):
            # if num = 0 -> IGNORE
            if nums[r]: #nonzero -> this if doesnt capture 0's
                #swap operation 
                nums[l], nums[r] = nums[r], nums[l]
                # increment left pts
                l+=1
        return nums
       
        
        