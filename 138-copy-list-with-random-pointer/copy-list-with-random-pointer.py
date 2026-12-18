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
            return None
        curr=head
        while curr:
            copy=Node(curr.val)
            copy.next=curr.next
            curr.next=copy
            curr=copy.next
        curr=head
        while curr:
            if curr.random:
                curr.next.random=curr.random.next
            curr=curr.next.next
        copy_head = head.next
        curr = head
        while curr is not None:
            copy = curr.next
            curr.next = copy.next
            copy.next = copy.next.next if copy.next is not None else None
            curr = curr.next

        return copy_head

        
        
        