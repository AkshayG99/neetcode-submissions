# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # find left and right heights
        # compare them
        tracker = True

        def height(root):
            nonlocal tracker
            if not root:
                return 0
            lh = height(root.left)
            rh = height(root.right)

            if abs(rh-lh) > 1:
                tracker = False
            
            return 1 + max(lh, rh)
        
        height(root)
        return tracker
                
