# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # need prev-null,curr-head , next 
        prev = None 
        curr = head 
        while(curr):
            next_node = curr.next #store next node in adv
            curr.next = prev #start turning 
            prev = curr #move prev by 1 
            curr = next_node #move curr by 1 
        return prev