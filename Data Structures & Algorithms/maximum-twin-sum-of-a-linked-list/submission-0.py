# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        slow, fast = head, head
        first_half = []
        while fast:
            first_half.append(slow.val)
            slow = slow.next
            fast = fast.next.next

        first_half.reverse()
        maximum = 0
        for val in first_half:
            twin_val = slow.val
            maximum = max(val + twin_val, maximum)
            slow = slow.next
        return maximum
        