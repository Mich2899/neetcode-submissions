# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        num1 = 0
        num2 = 0 
        sum = 0

        node1=l1
        i=0
        while(node1!=None):
            num1 += node1.val*(10**i)
            node1 = node1.next
            i+=1

        node2=l2
        i=0
        while(node2!=None):
            num2 += node2.val*(10**i)
            node2 = node2.next
            i+=1

        sum = num1 + num2
        dummy = ListNode(-1,None)
        result = dummy
        
        if(sum==0):
            node = ListNode(0,None)
            dummy.next = node
            return result.next

        i=0
        while((sum//10**i)>0):
            val = (sum//10**i)%10
            node = ListNode(val,None)
            dummy.next = node
            dummy = dummy.next
            i+=1

        return result.next
        
        