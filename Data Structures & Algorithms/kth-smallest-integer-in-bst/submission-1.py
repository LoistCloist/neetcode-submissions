# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = k
        res = root.val
        def traverse(root):
            nonlocal count, res

            if not root:
                return
            traverse(root.left)
            if count == 0:
                return
            count -= 1
            res = root.val
            traverse(root.right)
        traverse(root)
        return res