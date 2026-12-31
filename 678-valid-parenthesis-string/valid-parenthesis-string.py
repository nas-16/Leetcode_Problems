class Solution(object):
    def checkValidString(self, s):
        left = 0
        right = 0
        star = 0
        for char in s :
            if char == "(" :
                left += 1
            elif char == ")":
                right += 1
            else:
                star +=1
            if right > left + star :
                return False
                break
        left,right,star = 0,0,0
        for i in range(len(s)-1,-1,-1):
            if s[i] == "(" :
                left += 1
            elif s[i] == ")":
                right += 1
            else:
                star +=1
            if left > right + star :
                return False
                break
        return True
            



        