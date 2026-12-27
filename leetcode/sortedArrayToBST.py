# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        # im thinking to split in the midle so it becomes a bst and make it a recursive funtion is it is the best option 
        def b(l : int , r : int) -> TreeNode  | None:
            if l>r:
                return None
            m =(l+r)//2
            return TreeNode(nums[m],b(l,m-1),b(m+1,r))
            
        return b(0,len(nums)-1)
