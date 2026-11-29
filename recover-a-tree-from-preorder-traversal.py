# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import re
class Solution:
    def recoverFromPreorder(self, traversal: str) -> TreeNode | None:
        root = TreeNode()
        if "-" not in traversal:
            return TreeNode(int(traversal))

        depth = 0
        v = ""
        traversal_parsed = []
        for i in traversal:
            if i == '-' and v == "":
                depth += 1
            elif i == "-":
                traversal_parsed.append((depth, int(v)))
                v = ""
                depth = 1
            else:
                v += i
        
        traversal_parsed.append((depth, int(v)))
        print(traversal_parsed)

        def add_node(index, prev_depth):
            if index >= len(traversal_parsed): return (None, index)
            curr_node = traversal_parsed[index]
            depth = curr_node[0]
            val = curr_node[1]

            if depth > prev_depth:
                left_full = add_node(index + 1, depth)
                right_full = left_full if left_full[0] is None else add_node(left_full[1], depth)
                return (TreeNode(val, left_full[0], right_full[0]), right_full[1])
            else: return (None, index) 
        
        root = add_node(0, -1)[0]
        return(root)

        
        
        
