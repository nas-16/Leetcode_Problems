class Solution(object):
    def merge(self, intervals):
        intervals.sort()
        n = len(intervals)
        ans= []
        for i in range(n):
            if  not ans or ans[-1][1] < intervals[i][0]:
                ans.append(intervals[i])
            else :
                ans[-1][1] = max(ans[-1][1],intervals[i][1])           
        return ans
        
        