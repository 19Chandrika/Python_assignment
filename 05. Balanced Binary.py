# 5. Balanced Binary Tree Given a binary tree, determine if it is height-balanced. 
# Constraints: • The number of nodes in the tree is in the range [0, 5000]. 
# • -104 <= Node.val <= 104 
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isBalanced(self, root):

        def height(node):
            if node is None:
                return 0

            left_height = height(node.left)

            if left_height == -1:
                return -1

            right_height = height(node.right)

            if right_height == -1:
                return -1

            if abs(left_height - right_height) > 1:
                return -1

            return max(left_height, right_height) + 1

        return height(root) != -1

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

solution = Solution()

if solution.isBalanced(root):
    print("True")
else:
    print("False")