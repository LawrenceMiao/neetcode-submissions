# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def dfs(self, root, sequence) -> None:

        if root.left:
            self.dfs(root.left, sequence)
        sequence.append(root.val)
        if root.right:
            self.dfs(root.right, sequence)

    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        sequence: list[int] = []

        if root:
            self.dfs(root, sequence)
        else: 
            return []

        return sequence