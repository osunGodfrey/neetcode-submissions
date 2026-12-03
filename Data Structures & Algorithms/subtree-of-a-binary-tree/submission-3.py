# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def searchSubTree(root: Optional[TreeNode], subRoot: Optional[TreeNode]):
            if root is None:
                return True if subRoot is None else False
            if subRoot is None:
                return False
            if (root.val == subRoot.val):
                return (searchSubTree(root.left, subRoot.left)
                and searchSubTree(root.right, subRoot.right))
            else:
                return False

        if root is None:
                return True if subRoot is None else False
        if subRoot is None:
            return False
        if (root.val == subRoot.val):
            return ((searchSubTree(root.left, subRoot.left)
            and searchSubTree(root.right, subRoot.right))
            or (self.isSubtree(root.left, subRoot) 
            or self.isSubtree(root.right, subRoot)))
        else:
            return (self.isSubtree(root.left, subRoot) 
            or self.isSubtree(root.right, subRoot))
            
        