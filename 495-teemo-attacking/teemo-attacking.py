class Solution(object):
    def findPoisonedDuration(self, timeSeries, duration):
        poisoned = 0
        attacked = 0
        for i in range(len(timeSeries)):
            if timeSeries[i] > attacked :
                poisoned += duration
                attacked = timeSeries[i]  + (duration )
            else :
                poisoned += (timeSeries[i]  + (duration ))- attacked
                attacked =timeSeries[i] + (duration) 
        return poisoned