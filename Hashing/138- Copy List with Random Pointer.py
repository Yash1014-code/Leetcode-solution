"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        mp = {}
        old = head

        # Create new nodes
        while old:
            mp[old] = Node(old.val)
            old = old.next

        # Connect next and random pointers
        old = head

        while old:
            mp[old].next = mp.get(old.next)
            mp[old].random = mp.get(old.random)

            old = old.next

        return mp[head]
