# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def getHeight(node):
            """
            return height if balanced, else -1
            """
            if node is None:
                return 0    
            if abs(getHeight(node.right) - getHeight(node.left)) > 1:
                return -1
            
            if getHeight(node.right) != -1 and getHeight(node.left) != -1:
                return 1 + max(getHeight(node.right), getHeight(node.left))
            return -1

        
        return getHeight(root) != -1