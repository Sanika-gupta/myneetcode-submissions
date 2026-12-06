class Solution:
    def scoreOfString(self, s: str) -> int:
        # get ascii thro ord
        # iterate through every pair
        # take i & i+1 -> abs()
        res = 0
        for i in range(len(s)-1):
            # why len (s) - 1
            res +=  abs(ord(s[i]) - ord(s[i+1]))
         
        return res
        