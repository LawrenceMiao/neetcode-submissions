# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root: Optional[TreeNode]) -> tuple[int, int, bool]:

        root_left_left = root.val
        root_right_right = root.val
        root_left_right = root.val - 1
        root_right_left = root.val + 1
        valid1 = True
        valid2 = True

        if root.left:
            root_left_left, root_left_right, valid1 = self.dfs(root.left)

        if root.right:
            root_right_left, root_right_right, valid2 = self.dfs(root.right)

        return root_left_left, root_right_right, valid1 and valid2 and root.val > root_left_right and root.val < root_right_left


        

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        

        return self.dfs(root)[2]