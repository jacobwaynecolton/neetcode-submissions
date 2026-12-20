# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math
class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        # Creating a recursive helper function
        # which keeps track of the max value leading up to that node
        def dfs(node,prev_max):
            if not node:
                return 0
            if node.val >= prev_max:
                val = 1
                prev_max = node.val
            else:
                val = 0

            
            return val + dfs(node.left,prev_max) + dfs(node.right,prev_max)
        

        return dfs(root,-math.inf)