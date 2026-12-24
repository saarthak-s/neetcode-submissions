# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not (preorder or inorder):
            return None
        
        self.pre = 0
        idx_ino = {v:i for i,v in enumerate(inorder)}

        def dfs(l,r):
            if l>r:
                return None
            root = preorder[self.pre]
            self.pre += 1
            mid = idx_ino[root]
            node = TreeNode(root)

            left = dfs(l,mid-1)
            right = dfs(mid+1,r)
            
            node.left = left
            node.right = right
            return node
        return dfs(0,len(inorder)-1)

        