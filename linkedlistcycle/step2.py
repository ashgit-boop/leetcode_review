# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        tmp_node = head
        seen = set()

        while tmp_node:
            seen.add(tmp_node)
            if tmp_node.next:
                if tmp_node.next in seen:
                    return True
                tmp_node = tmp_node.next
            else:
                return False
        return False  # head == Noneの時用


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution2:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head

        while fast != None and fast.next != None:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
