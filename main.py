class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        if not curr:
            return None
        prox = head.next
        while prox:
            if curr.val == prox.val:
                curr.next = prox.next
                prox = prox.next
            else:
                curr = prox
                prox = prox.next
        return head

