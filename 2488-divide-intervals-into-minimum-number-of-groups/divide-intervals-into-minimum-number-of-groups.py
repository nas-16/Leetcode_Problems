import heapq

class Solution(object):
    def minGroups(self, intervals):
        intervals.sort()

        end_time = []

        for start, end in intervals:

            if end_time and end_time[0] < start:
                heapq.heapreplace(end_time, end)

            else:
                heapq.heappush(end_time, end)

        return len(end_time)