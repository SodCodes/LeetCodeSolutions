"""
Iterative Solution
Plan: Save the next node. Move the pointer to last node. Move last up. Move current node up.
Time: O (n) , each node in LL has same 4 constants steps peformed
Space: O(1) , there's 3 constant variables (last, nextnode, node) despite input size
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val      # the value stored in this node
        self.next = next    # pointer to the next node, or None if this is the last one

def reverse_list(head: ListNode | None) -> ListNode | None:
    last = None
    node = head
    
    #if head is None then None is returned
    while node:
        nextnode = node.next
        node.next = last
        last = node
        node = nextnode
        
    head = last
    return head
