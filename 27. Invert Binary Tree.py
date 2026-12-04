# 27. Invert Binary Tree: Given the root of a binary tree, invert the tree, and return its root. 
# Constraints: • The number of nodes in the tree is in the range [0, 100].
#  • -100 <= Node.val <= 100 
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def invertTree(root):
    if root is None:
        return None
    # Swap left and right children
    root.left, root.right = root.right, root.left
    # Invert left subtree
    invertTree(root.left)
    # Invert right subtree
    invertTree(root.right)
    return root