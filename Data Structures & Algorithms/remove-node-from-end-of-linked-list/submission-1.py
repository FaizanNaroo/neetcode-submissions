# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        crr = head
        size = 0
        prev = None

        while crr:
            size += 1
            crr = crr.next

        if size == n:
            return head.next

        crr = head
        pos = size - n

        for i in range(pos):
            prev = crr
            crr = crr.next

        prev.next = crr.next

        return head




