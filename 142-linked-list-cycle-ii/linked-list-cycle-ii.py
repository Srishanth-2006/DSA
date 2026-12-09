class Solution(object):
    def detectCycle(self, head):
        """
        :type head: ListNode
        :rtype: ListNode
        """
        ft = sl = head

        # Phase 1: Move pointers until they collide or reach the end
        while ft is not None and ft.next is not None:
            sl = sl.next
            ft = ft.next.next
            if sl == ft:
                break
        else:
            # If the while loop finished normally without breaking, there is no cycle
            return None

        # Phase 2: Find the entrance of the cycle (your exact logic!)
        sl = head
        while sl != ft:
            sl = sl.next
            ft = ft.next

        return sl    