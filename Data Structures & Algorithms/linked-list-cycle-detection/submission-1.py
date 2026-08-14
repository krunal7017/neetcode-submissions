# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        initial = True
        while fast and fast.next:
            if fast == slow and not initial:
                return True
            else:
                initial = False
                slow = slow.next
                fast = fast.next.next
        
        return False
        