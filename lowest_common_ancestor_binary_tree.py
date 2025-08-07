# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


from dataclasses import dataclass
from typing import Optional

@dataclass
class TreeNode:
    val:int 
    left:Optional['TreeNode'] = None
    right:Optional['TreeNode'] = None

"""
datastruct - 
    p - find defs p 
    q - find dfs q 
    find intersection
    return the last
    
"""


class Solution:
    
    def find_path( self, node:TreeNode, target, path:[]): 
        if node is None: 
            return None
        path.append(node.val)
        if node is target: 
            return path
        if self.find_path( node.left, target,path) or self.find_path( node.right, target, path):
            return path  
        path.pop()
        return None 


    def lowestCommonAncestor(self, 
        root: TreeNode, 
        p: TreeNode, 
        q: TreeNode) -> TreeNode:

        path_q = self.find_path(root,q,[])
        path_p = self.find_path(root,p,[])

        common_path = set(path_p)  & set(path_q)
        result = max(common_path)            
        return result

if __name__ == "__main__":
    s = Solution()
    # Build the tree explicitly (LeetCode example: [3,5,1,6,2,0,8,null,null,7,4])
    # Tree structure:
    #         3
    #       /   \
    #      5     1
    #     / \   / \
    #    6   2 0   8
    #       / \
    #      7   4
    # Explicitly build the tree node-by-node

    n7 = TreeNode(7)
    n4 = TreeNode(4)
    n6 = TreeNode(6)
    n2 = TreeNode(2)
    n0 = TreeNode(0)
    n8 = TreeNode(8)
    n5 = TreeNode(5)
    n1 = TreeNode(1)
    n3 = TreeNode(3)

    n2.left = n7
    n2.right = n4
    n5.left = n6
    n5.right = n2
    n1.left = n0
    n1.right = n8
    n3.left = n5
    n3.right = n1

    root = n3
    p = n5
    q = n1

    result = s.lowestCommonAncestor(root, p, q)
    print(f"LCA of 5 and 1: {result if not hasattr(result, 'val') else result.val}") # 3

    # Second activation: p=5, q=4
    # Input: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4
    # Output: 5
    # Explanation: The LCA of nodes 5 and 4 is 5, since a node can be a descendant of itself according to the LCA definition.
    # Reuse the same nodes as above
    p2 = n5  # Node with value 5
    q2 = n4  # Node with value 4
    result2 = s.lowestCommonAncestor(root, p2, q2)
    print(f"LCA of 5 and 4: {result2 if not hasattr(result2, 'val') else result2.val}") # 5
