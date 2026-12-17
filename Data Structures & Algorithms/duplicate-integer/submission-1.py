
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        '''brute force 2 loops
        '''
        seen = set()
        # hashmap - store the number and its freq
        for i in range(len(nums)):
            if nums[i] not in seen:
                seen.add(nums[i])
            elif nums[i] in seen:
                return True #has duplicate
        return False