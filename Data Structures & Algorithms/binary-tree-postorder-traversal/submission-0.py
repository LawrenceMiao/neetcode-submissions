# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dfs(self, root: Optional[TreeNode], order: list):
        if root.left:
            self.dfs(root.left, order)

        if root.right:
            self.dfs(root.right, order)

        order.append(root.val)

    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        order = list()

        if not root:
            return []

        self.dfs(root, order)

        return order