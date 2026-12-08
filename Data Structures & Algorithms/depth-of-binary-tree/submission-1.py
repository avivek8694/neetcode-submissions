# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        # else:
        #     if root.left != 0:
        #         leftDepth = self.maxDepth(root.left)
        #     if root.right != 0:
        #         rightDepth = self.maxDepth(root.right)

        # if leftDepth >= rightDepth:
        #     return leftDepth+1
        # else:
        #     return rightDepth+1

        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
