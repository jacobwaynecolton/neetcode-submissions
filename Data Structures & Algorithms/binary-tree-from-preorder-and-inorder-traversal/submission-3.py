# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Creating a dictionary to keep track of the value -> index association for the inorder list
        inorder_idx = {v:i for i,v in enumerate(inorder)}

        # Using iter() for the preorder list so that i can iterate through it in the recursive calls
        iter_pre = iter(preorder)


        # Using pointers rather than slicing the list, because slicing creates duplicates
        def dfs(left,right):
            if left > right:
                return 
            
            # Sequencing of this dfs abides by preordering -- meaning print,left,right
            # so first obtain the current value from the iterable
            val = next(iter_pre)

            # Using our dictionary to obtain its position in inorder
            val_pos = inorder_idx[val] 

            node = TreeNode(val)
            
            node.left = dfs(left,val_pos-1)
            node.right = dfs(val_pos+1,right)

            return node
    
        return dfs(0, len(inorder)-1)







