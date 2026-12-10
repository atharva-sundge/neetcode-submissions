class Solution:
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0, head)
        slow = dummy
        fast = dummy

        # move fast n+1 steps ahead
        for _ in range(n + 1):
            fast = fast.next

        # move both until fast hits the end
        while fast:
            slow = slow.next
            fast = fast.next

        # remove the nth node from end
        slow.next = slow.next.next

        return dummy.next