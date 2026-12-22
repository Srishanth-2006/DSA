class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stk = []
        for i in s:
            if i != ']':
                stk.append(i)
            else:
                tp = ''
                while stk[-1] != '[':
                    tp = stk.pop() + tp
                stk.pop()

                num_str = ''
                while stk and stk[-1].isdigit():
                    num_str = stk.pop() + num_str
                stk.append(int(num_str) * tp)

        return "".join(stk)