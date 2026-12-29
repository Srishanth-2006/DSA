class Solution(object):
    def evalRPN(self, tokens):
        """
        :type tokens: List[str]
        :rtype: int
        """
        stk=[]
        op={
            '+': lambda a,b:a+b,
            '-': lambda a,b: a - b,
            '*': lambda a, b: a * b,
            '/': lambda a, b: int(float(a) / b)
        }
        for i in tokens:
            if i in op:
                n1=int(stk.pop())
                n2=int(stk.pop())
                stk.append(op[i](n2,n1))
            else:
                stk.append(i)
        return int(stk[0])