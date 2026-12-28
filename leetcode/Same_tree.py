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


if __name__ == "__main__":
    solution = Solution()

    # Identical trees
    p = TreeNode(1, TreeNode(2), TreeNode(3))
    q = TreeNode(1, TreeNode(2), TreeNode(3))
    print(solution.isSameTree(p, q))

    # Trees with the same values in a different structure
    p = TreeNode(1, TreeNode(2), None)
    q = TreeNode(1, None, TreeNode(2))
    print(solution.isSameTree(p, q))

    # Different values
    p = TreeNode(1, TreeNode(2), TreeNode(1))
    q = TreeNode(1, TreeNode(1), TreeNode(2))
    print(solution.isSameTree(p, q))

    # Both trees are empty
    print(solution.isSameTree(None, None))


