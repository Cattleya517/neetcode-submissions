# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        def split(root):
            if root is None:
                return None
            s, f = root, root.next
            while f and f.next:
                s = s.next
                f = f.next.next
            latter = s.next
            s.next = None
            return latter
        
        def reverse(root):
            prev, curr = None, root
            while curr:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            return prev
        
        latter = split(head)
        latter = reverse(latter)


        while head and latter:
            tp1 = head.next
            head.next = latter
            head = tp1

            tp2 = latter.next
            latter.next = head
            latter = tp2
        
