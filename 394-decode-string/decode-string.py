class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stk = []
        for i in s:
            if i == ']':
                sp = ''
                while stk[-1] != '[':
                    sp = stk.pop() + sp
                stk.pop()

                num = ''
                while stk and stk[-1].isdigit():
                    num = stk.pop() + num

                sp = int(num) * sp
                stk.append(sp)
            else:
                stk.append(i)
        return ''.join(stk)