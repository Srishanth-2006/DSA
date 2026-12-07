"""
# Definition for a Node.
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution(object):
    def copyRandomList(self, head):
        """
        :type head: Node
        :rtype: Node
        """
        if head is None:
            return head
        mapping = {}
        curr = head
        while curr is not None:
            mapping[curr] = Node(curr.val)
            curr = curr.next

        orig_head = head
        while head is not None:
            mapping[head].next = mapping.get(head.next)
            mapping[head].random = mapping.get(head.random)
            head = head.next

        return mapping[orig_head]
        
        
        