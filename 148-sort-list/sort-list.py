class Solution(object):
    def sortList(self, head):
        if head is None or head.next is None:
            return head

        # 1. Find the middle node and split the list into two halves
        slow = head
        fast = head.next
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        right_head = slow.next
        slow.next = None

        # 2. Recursively sort both halves
        left = self.sortList(head)
        right = self.sortList(right_head)

        # 3. Merge the two sorted linked lists
        dummy = ListNode(0)
        curr = dummy
        while left is not None and right is not None:
            if left.val <= right.val:
                curr.next = left
                left = left.next
            else:
                curr.next = right
                right = right.next
            curr = curr.next

        curr.next = left if left is not None else right
        return dummy.next