# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        root.left, root.right = root.right, root.left

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root

        # Time: We are doing constant swap for each node, to O(n)
        # Space: O(h), h is height of tree because are story for the Node while doign DFS. in other words that stack wil be open, until it reaches its bottom
        