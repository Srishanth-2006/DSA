class Solution(object):
    def sortList(self, head):
        # Base case: 0 or 1 node is already sorted
        if not head or not head.next:
            return head

        # 1. Split the list into two halves using slow & fast pointers
        prev, slow, fast = None, head, head
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        prev.next = None  # Cut the list into left (`head`) and right (`slow`)

        # 2. Recursively sort both halves
        left = self.sortList(head)
        right = self.sortList(slow)

        # 3. Merge the two sorted halves
        dummy = ListNode(0)
        curr = dummy
        while left and right:
            if left.val < right.val:
                curr.next = left
                left = left.next
            else:
                curr.next = right
                right = right.next
            curr = curr.next

        curr.next = left if left else right
        return dummy.next