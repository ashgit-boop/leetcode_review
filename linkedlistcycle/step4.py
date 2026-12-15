class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        node = head # 名前はtmp_nodeではなくnodeで行きましょう
        seen = set()

        while node is not None:
            if node not in seen:
                seen.add(node)
                node = node.next
                continue
            return True
        return False
