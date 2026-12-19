class MinStack(object):
    def __init__(self):
        self.stack = []  # stores (value, min_so_far)

    def push(self, val):
        curr_min = val if not self.stack else min(val, self.stack[-1][1])
        self.stack.append((val, curr_min))

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1][0]

    def getMin(self):
        return self.stack[-1][1]