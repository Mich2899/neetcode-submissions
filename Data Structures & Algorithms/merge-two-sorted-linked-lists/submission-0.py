# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode(-1,None)
        p1 = list1
        p2 = list2
        resulting = dummy

        while(p1!= None and p2!=None):
            if(p1.val<=p2.val):
                dummy.next=p1
                p1=p1.next
            
            else:
                dummy.next=p2
                p2=p2.next

            dummy = dummy.next

        while(p1!=None):
            dummy.next = p1
            p1=p1.next
            dummy = dummy.next

        while(p2!=None):
            dummy.next = p2
            p2=p2.next
            dummy = dummy.next

        return resulting.next
        