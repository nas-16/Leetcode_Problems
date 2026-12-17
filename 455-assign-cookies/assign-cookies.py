class Solution(object):
    def findContentChildren(self, g, s):
        g.sort()
        s.sort()
        cookie_index = 0
        child_index = 0
        satisfied_child = 0
        while cookie_index < len(s) and child_index < len(g):
            if s[cookie_index] >= g[child_index] :
                satisfied_child += 1
                cookie_index += 1
                child_index += 1
            else :
                cookie_index += 1
        return satisfied_child