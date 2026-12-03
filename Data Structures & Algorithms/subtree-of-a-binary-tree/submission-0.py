# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        head = root
        stack = [head]
        while len(stack) != 0 and head:
            elt = stack.pop()
            if elt.left:
                stack.append(elt.left)
            if elt.right:
                stack.append(elt.right)
            if self.isSameTree(elt, subRoot):
                return True
        return False
        
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if not p and q:
            return False
        if not q and p:
            return False
        if not p.val == q.val:
            return False
        return self.isSameTree(p.right, q.right) and self.isSameTree(p.left, q.left)