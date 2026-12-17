class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        arr = []
        pairs = {")": "(", "]": "[", "}": "{"}

        for i in s:
            if i in ["(", "[", "{"]:
                arr.append(i)
            else:
                if not arr or arr[-1] != pairs[i]:
                    return False
                arr.pop()

        return len(arr) == 0