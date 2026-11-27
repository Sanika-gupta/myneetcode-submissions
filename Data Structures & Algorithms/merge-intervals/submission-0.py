class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort by start val first then merge
       
        intervals.sort(key = lambda x : x[0])
        # intialise res w/ first interval
        res = [intervals[0]]
        # 1st iteration result =  [1,3]
        for curr in intervals[1:]:
# if curr overlaps with last merged interval if curr start <= prev end -> they overlap
            if curr[0] <= res[-1][1]: 
                 # merge
                res[-1][1] = max(res[-1][1], curr[1]) #why curr[1] is being compared
            else:
                #append normallu
                res.append(curr)
        return res
# -1 -2 => 0 , 1 second[1] means accessing the end of interval 

           
       
