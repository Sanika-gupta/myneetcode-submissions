from collections import Counter
class Solution:
    def firstUniqChar(self, s: str) -> int:
        # unique means - occurs only once throughout the string
        # for each character, walk the entire string and count how many times that character appears. If the count is exactly 1
        counts = Counter(s) #first pass - counts all char
        for i , c in enumerate(s): #second pass
            if counts[c] ==1:
                return i
        return -1

        '''def count_char(s, target):
            # loop thro s
            count = 0
            for i in range(len(s)):
                
                if s[i] == target:
                    count+=1
            return count
        for i in range(len(s)):

            count = count_char(s, s[i])
            if count == 1:
                return i
            
        return -1'''