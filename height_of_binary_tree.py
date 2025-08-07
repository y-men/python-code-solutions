#Height of a Binary Tree
from dataclasses import dataclass
from typing import Optional

@dataclass
class Node:
    info: Optional[int] = None
    left: Optional['Node'] = None
    right: Optional['Node'] = None

def height( root):
    if not root or not (root.left or root.right): return 0 
    return 1 + max(height( root.left), height( root.right)) 


    
if __name__ == '__main__':
    # Create the tree from the image:
    #       3
    #      / \
    #     2   5
    #    /   / \
    #   1   4   6
    #            \
    #             7
    
    # Build the tree
    root = Node(info=3)
    root.left = Node(info=2)
    root.right = Node(info=5)
    
    root.left.left = Node(info=1)
    
    root.right.left = Node(info=4)
    root.right.right = Node(info=6)
    
    root.right.right.right = Node(info=7)
    
    # Test the height calculation
    print(f"Height of the tree: {height(root)}")
    
