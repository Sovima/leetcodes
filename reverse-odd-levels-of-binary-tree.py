# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def reverseOddLevels(self, root: TreeNode | None) -> TreeNode | None:
        if not root: return root
        from collections import deque
        level = 0
        q = deque()
        q.append(root)
        # for every even layer reverse the nodes
        # for every odd layer, flip the left/right nodes and then reverse


        while True:
            # go through nodes by layer
            nodes = len(q)
            next_layer = deque()
            for i in q:
                if not i.left: return root
                next_layer.append(i.left)
                next_layer.append(i.right)
            # reassign the nodes
            t = len(next_layer) - 1
            for i in range(len(q)):
                if level % 2 == 0:
                    q[i].left = next_layer[t - 2 * i]
                    q[i].right = next_layer[t - 2 * i - 1]
                else:
                    q[i].left = next_layer[t - 2 * i - 1]
                    q[i].right = next_layer[t - 2 * i]
            q = next_layer
            level += 1

        return root

        
