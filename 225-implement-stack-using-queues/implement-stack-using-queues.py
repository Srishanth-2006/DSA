from collections import deque


class MyStack(object):

    def __init__(self):
        self.arr1 = deque()
        self.arr2 = deque()

    def push(self, x):
        self.arr1.append(x)

    def pop(self):
        while len(self.arr1) > 1:
            self.arr2.append(self.arr1.popleft())
        top_val = self.arr1.popleft()
        self.arr1, self.arr2 = self.arr2, self.arr1
        return top_val

    def top(self):
        while len(self.arr1) > 1:
            self.arr2.append(self.arr1.popleft())
        top_val = self.arr1.popleft()
        self.arr2.append(top_val)
        self.arr1, self.arr2 = self.arr2, self.arr1
        return top_val

    def empty(self):
        return not self.arr1