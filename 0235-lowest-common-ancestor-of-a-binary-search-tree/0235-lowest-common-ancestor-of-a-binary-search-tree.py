# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or p == root or q == root:
            return root

        left_tree = self.lowestCommonAncestor(root.left,p,q)
        right_tree = self.lowestCommonAncestor(root.right,p,q)

        if not left_tree:
            return right_tree
        elif not right_tree:
            return left_tree
        else:
            return root
         