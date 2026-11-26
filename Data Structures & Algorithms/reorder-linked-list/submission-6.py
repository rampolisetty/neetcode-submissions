# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    # Time: O(n)
    # Space: O(1) (in-place)
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        first = head
        second = slow.next
        slow.next = None
        prev, cur = None, second
        while cur:
            next = cur.next
            cur.next = prev
            prev = cur
            cur = next
        first, second = head, prev
        while second:
            first.next, first = second, first.next
            second.next, second = first, second.next
