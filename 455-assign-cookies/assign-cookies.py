class Solution(object):
    def findContentChildren(self, g, s):
        g.sort()
        s.sort()
        l = 0
        r = 0
        count = 0
        while l < len(s) and r < len(g):
            if s[l] >= g[r] :
                count += 1
                l += 1
                r += 1
            else :
                l += 1
        return count