# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        if(len(lists)==0):
            return None
        
        if(len(lists)==1):
            return lists[0]
        
        while(len(lists)>1):
            newList = []
            for i in range(0, len(lists),2):
                if(i+1==len(lists)):
                    newList.append(lists[i])
                    continue
                    
                resulting = ListNode(-10001,None)
                slow = lists[i]
                dummy = resulting
                fast = lists[i+1]
                while(slow!=None and fast!=None):
                    if(slow.val>fast.val):
                        resulting.next  = fast
                        fast = fast.next
                    elif(slow.val<=fast.val):
                        resulting.next = slow
                        slow = slow.next
                    resulting = resulting.next

                while(slow!=None):
                    resulting.next = slow
                    slow = slow.next
                    resulting = resulting.next

                while(fast!=None):
                    resulting.next = fast
                    fast = fast.next
                    resulting = resulting.next

                newList.append(dummy.next)
                
            lists = newList

        return lists[0]

            