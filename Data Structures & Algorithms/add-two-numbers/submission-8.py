# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        prev_total_node = None
        head_total_node = None
        first_itr = True
        carry_over = None

        while l1 or l2:
            # Getting the values for the two current nodes
            if not l1:
                first_val = 0
            else:
                first_val = l1.val
            if not l2:
                second_val = 0
            else:
                second_val = l2.val
            print(f'{first_val} {second_val} {carry_over}')
            if carry_over is not None:
                total = first_val+second_val + carry_over
            else: 
                total = first_val+second_val
            if total > 9:
                remainder = total % 10 
                carry_over = total // 10
                total_node = ListNode(remainder,None)
            else:
                remainder = 0
                carry_over = None
                total_node = ListNode(total,None)
            
            
            if first_itr:
                head_total_node = total_node
            first_itr=False
            if prev_total_node:
                prev_total_node.next = total_node
            prev_total_node = total_node
            
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        if carry_over is not None:
            prev_total_node.next = ListNode(carry_over,None)

        return head_total_node
            
