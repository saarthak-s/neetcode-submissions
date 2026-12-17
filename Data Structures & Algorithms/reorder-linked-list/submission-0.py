# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        dummy = ListNode(0,head)
        slow,fast = dummy,dummy
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        list2 = slow.next
        
        slow.next = None
        
        curr = list2
        prev = None
        while curr:
            nex = curr.next
            curr.next = prev
            prev = curr
            curr = nex

        
        list2 = prev
        curr = head
        
        while curr:
            temp = curr.next
            curr.next = list2
            list2 = temp
            curr = curr.next

            


        