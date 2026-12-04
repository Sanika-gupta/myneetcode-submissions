class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # nums arr exists create arr 2 where
        res = []
        for x in range(2):
            for num in nums:
                res.append(num)
        return res
        