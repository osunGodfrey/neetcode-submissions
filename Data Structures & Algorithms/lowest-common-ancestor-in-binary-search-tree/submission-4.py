# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if root is None:
            return None

        l = self.lowestCommonAncestor(root.left, p, q)
        r = self.lowestCommonAncestor(root.right, p, q)

        # if (l is not None) and (r is not None):
        #     print(l.val, r.val)
        # elif (l is None) and (r is not None):
        #     print(None, r.val)
        # elif (l is not None) and (r is None):
        #     print(l.val, None)
        # elif (l is None) and (r is None):
        #     print(None, None)

        if (l is None) and (r is None):
            if (root == p) or (root == q):
                return root
        elif r is None:
            if ((l == q) and (root == p) or (l == p) and (root == q)):
                return root
            return l
        elif l is None:
            if ((r == q) and (root == p) or (r == p) and (root == q)):
                return root
            return r
        else:
            if (l == p) and (r == q) or (l == q) and (r == p):
                return root
        
        return None





        