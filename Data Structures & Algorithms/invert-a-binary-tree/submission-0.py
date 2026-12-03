# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        head = root
        stack = [head]
        while len(stack) != 0 and head:
            elt = stack.pop()
            if elt.left:
                stack.append(elt.left)
            if elt.right:
                stack.append(elt.right)
            temp = elt.left
            elt.left = elt.right
            elt.right = temp
        return root
        