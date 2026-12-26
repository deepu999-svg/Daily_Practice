# Definition for a binary tree node.
import copy
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        l1=[]
        

        def inorder(root):
            if root is None:
                l1.append("null")
                return
            else:
                l1.append(root.val)
            if root.left != None:
                inorder(root.left)
            else:
                l1.append("null")
            if root.right!= None:
                inorder(root.right)
            else:
                l1.append("null")
            
        inorder(p)


        l2 = copy.deepcopy(l1)
        l1=[]

        inorder(q)
        if l1==l2:
            return True
        else:
            return False

# it is normal approach but i came up with on my own and it has the best time complexity 