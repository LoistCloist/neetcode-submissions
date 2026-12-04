# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # left, process, right
        # use bfs
        if not root:
            return []
        queue = deque([root])
        output = []
        while queue:
            lvl_size = len(queue)
            arr = []
            for _ in range(lvl_size):
                curr = queue.popleft()
                arr.append(curr.val)
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
            output.append(arr)
        return output