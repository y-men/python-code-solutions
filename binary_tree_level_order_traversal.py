# Definition for a binary tree node.
from typing import Optional, List
from unittest import result
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # level =[]
        # if root == None: 
        #     pass
        # else: 
        #     level.append([root.val])
        #     level.append([self.levelOrder(root.left), self.levelOrder(root.right)])
        #     return level

        if not root: return []
            
        result = []
        q = [root]
        while q: 
            level_size = len(q)
            l = []
            for _ in range(level_size):
                n = q.pop(0)
                l.append(n.val)    
                if n.left: q.append(n.left)
                if n.right: q.append(n.right)
            result.append(l)
        return result



            
            
if __name__ == '__main__':
    # root = TreeNode(3)
    # root.left = TreeNode(9)
    # root.right = TreeNode(20)
    # root.right.left = TreeNode(15)
    # root.right.right = TreeNode(7) 
    # print(Solution().levelOrder(root)) #[[3],[9,20],[15,7]]

    root = TreeNode()
    root.val = None
    root.left = None
    root.right = None
    print(Solution().levelOrder(root)) 






