# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import heapq
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if not root:
            return 0

        heap = []
        def preorder(root):
            if root:
                
                heapq.heappush(heap,-root.val)
                if len(heap) > k:
                    heapq.heappop(heap)
                preorder(root.left)
                preorder(root.right)

        preorder(root)
        return -heap[0]

         

