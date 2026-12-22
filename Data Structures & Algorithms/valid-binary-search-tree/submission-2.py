# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:\

        # As we descend we keep the value which it must be less than, and the value which it must be greater than
        # if we branch left we update the value it must be less than, vice versa if we branch right
        def dfs(node,less_than,greater_than):
           # Calculating whether this node upholds the validation conditions
            if not node:
                return True
            if node.val > greater_than and node.val < less_than:
                value = True
            else:
                value = False
            

            left = dfs(node.left,node.val,greater_than)
            right = dfs(node.right,less_than,node.val)
            
            return value and left and right
        

        return dfs(root,math.inf,-math.inf)
              
        
