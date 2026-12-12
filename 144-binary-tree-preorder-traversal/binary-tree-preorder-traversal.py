# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        preorder=[]
        if root == None:
            return preorder
        st=[root]
        while st:
            x=st.pop()
            preorder.append(x.val)
            if x.right:
                st.append(x.right)
            if x.left:
                st.append(x.left)
        return preorder