# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        tmp_node = head
        seen = []

        while tmp_node:
            seen.append(tmp_node)
            if tmp_node.next:
                if tmp_node.next in seen:
                    return True
                tmp_node = tmp_node.next
            else:
                return False
        return False  # head is Noneの時用

