class Solution(object):
    def eraseOverlapIntervals(self, intervals):
        prev_end =float('-inf')
        count = 0
        intervals.sort(key=lambda x: x[1])
        for i in range(len(intervals)):
            if intervals[i][0] < prev_end :
                count += 1
            else:
                prev_end = intervals[i][1] 

        return count
        