# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Return early if root is invalid.
        if not root:
            return 0
        # first start by inserting root into queue.
        queue = [root]
        depth = 0
        while (len(queue) > 0):
            depth += 1
            lvl_size = len(queue)
            for _ in range(lvl_size):
                node = queue.pop(0)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return depth
                