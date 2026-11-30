class Solution:
    def addTwoNumbers(self, l1, l2):
        carry = 0
        final = ListNode(0)
        head = final

        while l1 and l2:
            add = l1.val + l2.val + carry

            remainder = add % 10
            carry = add // 10

            res = ListNode(remainder)
            final.next = res
            final = final.next

            l1 = l1.next
            l2 = l2.next
        while l1:
            add = l1.val + carry
            remainder = add % 10
            carry = add // 10

            final.next = ListNode(remainder)
            final = final.next
            l1 = l1.next

        while l2:
            add = l2.val + carry
            remainder = add % 10
            carry = add // 10

            final.next = ListNode(remainder)
            final = final.next
            l2 = l2.next
        if carry:
            final.next = ListNode(carry)

        return head.next