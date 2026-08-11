# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
Left side: If there is nothing on left, add it, 
leaf node: no left or right -> add it
right side: if there nothing on right then add it, 

Or bfs:
add the extreme nods or leaf node.. on both end of each later...
"""

class Solution:
    def boundaryOfBinaryTree(self, root: Optional[TreeNode]) -> List[int]:
        left_boundary = []
        right_boundry = []
        leaves = []

        if not root.left and not root.right:
            return [root.val]
   

        
        def is_leaf(node):
            if not node.left and not node.right:
                return True
            else:
                return False
        
        def get_left_boundary(node):
            while node:
                if not is_leaf(node):
                    left_boundary.append(node.val)
                if node.left:
                    node = node.left
                else:
                    node = node.right

        def get_right_boundary(node):
            temp = []
            while node:
                if not is_leaf(node):
                    temp.append(node.val)
                if node.right:
                    node = node.right
                else:
                    node = node.left
            right_boundry.extend(temp[::-1])


        def collect_leaves(node):
            if not node: return
            if not node.left and not node.right:
                leaves.append(node.val)
                return
            collect_leaves(node.left)
            collect_leaves(node.right)
        
        
        if root.left:
            get_left_boundary(root.left)
        
        # Get leaves
        collect_leaves(root)
        
        # Get right boundary (start from root.right if exists)
        if root.right:
            get_right_boundary(root.right)
        
        result = [root.val] + left_boundary + leaves + right_boundry
        return result

        
        