# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        count = 0
        val = None


        def dfs(node,k):
            nonlocal count,val
            if not node:
                return
 
            dfs(node.left,k)

            count += 1

            if count == k:
                val = node.val
                return             
            dfs(node.right,k)

        dfs(root,k)

        return val