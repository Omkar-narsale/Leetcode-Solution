# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0, head)
        i = dummy
        j = dummy

        # Move j ahead by n steps
        for _ in range(n):
            j = j.next

        # Move both pointers until j reaches the last node
        while j.next is not None:
            i = i.next
            j = j.next

        # Delete the nth node from the end
        i.next = i.next.next

        return dummy.next
