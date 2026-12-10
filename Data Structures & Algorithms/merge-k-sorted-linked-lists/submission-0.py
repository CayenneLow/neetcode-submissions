# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None
        
        while len(lists) > 1:
            mergedLists = []
            i = 0
            while i < len(lists):
                list1 = lists[i]
                list2 = lists[i+1] if (i+1) < len(lists) else None
                mergedLists.append(self.mergeList(list1, list2))
                i += 2
            # At this point, lists has been shrunk to half its size because we've merged in two at a time
            # Now, continue merging until only one left
            lists = mergedLists
        # At this point there would only be 1 item in lists
        return lists[0]


    def mergeList(self, list1: Optional[ListNode], list2: Optional[ListNode]):
        dummy = ListNode()
        curr = dummy
        
        while list1 and list2:
            if list1.val < list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        
        if list1:
            curr.next = list1
        if list2:
            curr.next = list2

        return dummy.next