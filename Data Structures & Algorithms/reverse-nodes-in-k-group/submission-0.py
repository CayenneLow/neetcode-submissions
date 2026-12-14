# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        stack = []
        dummy = ListNode()
        prev = dummy

        while head != None:
            if len(stack) == k:
                while len(stack) > 0:
                    node = stack.pop()
                    prev.next = node
                    prev = prev.next
                prev.next = head
            stack.append(head)
            head = head.next

        if len(stack) == k:
            while len(stack) > 0:
                node = stack.pop()
                prev.next = node
                prev = prev.next
            prev.next = head

        return dummy.next