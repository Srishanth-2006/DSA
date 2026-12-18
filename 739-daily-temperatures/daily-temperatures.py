class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        arr=[0]*len(temperatures)
        stack=[]
        for i,num in enumerate(temperatures):
            while stack and temperatures[stack[-1]]<num:
                pi=stack.pop()
                arr[pi]=i-pi
            stack.append(i)
        return arr
        

        