# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def IsSame(self, NodeOne, NodeTwo): 
        if NodeOne is None or NodeTwo is None: 
            if NodeOne is None and NodeTwo is None: 
                return True
            return False

        if NodeOne.val== NodeTwo.val: 
            right= self.IsSame(NodeOne.right, NodeTwo.right)
            left= self.IsSame(NodeOne.left, NodeTwo.left)
            return (right and left)

        return False
        
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if self.IsSame(root, subRoot): 
            return True
        
        if root: 
            if self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot):
                return True
        
        return False
        
