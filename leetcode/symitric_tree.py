# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, p: TreeNode | None) -> bool:
        l1=[]
        l2=[]
        # for left side mirros the left right sides so they match
        def left_order(root):
            if root is not None:
                l1.append(root.val)
            else:
                return
            if root.left is not None:
                left_order(root.left)
            else:
                l1.append("null")
            if root.right is not None:
                left_order(root.right)
            else:
                l1.append("null")
            
            #for right side mirros the left right sides so they match
        def right_order(root):
                if root is not None:
                    l2.append(root.val)
                else:
                    return
                if root.right is not None:
                    right_order(root.right)
                else:
                    l2.append("null")
                if root.left is not None:
                    right_order(root.left)
                else:
                    l2.append("null")
        if p is None:
            return True
        else:
            left_order(p.left)
            right_order(p.right)
        return l1 == l2

            
            

        