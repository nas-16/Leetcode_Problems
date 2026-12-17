class Solution(object):
    def canJump(self, nums):
        max_ind = 0
        for i in range(len(nums)):
            if i > max_ind :
                return False
            max_ind = max(max_ind,nums[i]+i)
        return True
        