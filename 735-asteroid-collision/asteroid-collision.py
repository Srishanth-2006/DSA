class Solution(object):
    def asteroidCollision(self, asteroids):
        """
        :type asteroids: List[int]
        :rtype: List[int]
        """
        stk = []
        for i in asteroids:
            while stk and (i < 0 and stk[-1] > 0):
                if abs(stk[-1]) < abs(i):
                    stk.pop()       # stk[-1] explodes; i keeps fighting
                    continue
                elif abs(stk[-1]) == abs(i):
                    stk.pop()       # both explode; stop loop
                break               # i exploded; stop loop (stk[-1] stays)
            else:
                stk.append(i)       # runs only if loop never hit break
        return stk