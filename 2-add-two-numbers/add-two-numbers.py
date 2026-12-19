# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        if not l1:
            return l2
        if not l2:
            return l1
        carry = 0
        curr1 = l1
        curr2 = l2
        head= None
        curr = None
        while curr1 and curr2:
            val = curr1.val + curr2.val + carry
            carry = 0
            if val > 9:
                carry = 1
                val = val % 10
            newNode = ListNode(val)
            if not head:
                head = newNode
                curr = head
            else:
                curr.next = newNode
                curr = curr.next
            curr1 = curr1.next
            curr2 = curr2.next
        
        while curr1:
            val = curr1.val + carry
            carry = 0
            if val > 9:
                carry = 1
                val = val % 10
            newNode = ListNode(val)
            
            curr.next = newNode
            curr = curr.next
            curr1 = curr1.next
        
        while curr2:
            val = curr2.val + carry
            carry = 0
            if val > 9:
                carry = 1
                val = val % 10
            newNode = ListNode(val)
            
            curr.next = newNode
            curr = curr.next
            curr2 = curr2.next
        
        if carry:
            newnode = ListNode(1)
            curr.next = newnode
        return head
        
            

        