"""
    - Given a binary tree, calculate sums of all paths from leaves to root
    - Example: Tree with nodes [7,3,2,5,6,8,9] should return sum of all leaf-to-root paths
    - **Difficulty**: Medium | **Time**: 20-25 minutes

"""
from dataclasses import dataclass
from signal import valid_signals
from typing import List, Optional


@dataclass
class Node: 
    val:int 
    left = None
    right = None 

"""
- dsf until leaf 
    count vals + aggregate
    leaf -> append to []
    return sum of list
"""    
def dfs( n:Optional[Node],current, path ) -> List : 
    if not n.left and not n.right:
        path.append( current+n.val)
        return path
    else:
        current += n.val
        dfs( n.left, current, path)
        dfs( n.right, current, path)
        return path
    

def sumOfAllPaths( root:Node ):
    paths = dfs( root,0,[])
    return sum(paths)

if __name__ == "__main__":
# Create an example tree
    root = Node(7)
    root.left = Node(3)
    root.right = Node(2)
    root.left.left = Node(5)
    root.left.right = Node(6)
    root.right.left = Node(8)
    root.right.right = Node(9)
    print(sumOfAllPaths(root)) # Output: 66

# Draw the tree in ascii 
#       7
#      / \
#     3   2
#    / \  / \
#   5   6 9  8
#            
#             

