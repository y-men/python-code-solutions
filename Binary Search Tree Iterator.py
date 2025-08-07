"""
    - Implement iterator for BST with next() and hasNext() methods
    - Should traverse in-order with O(h) memory usage
"""
"""
 - traverse bst using len(q) == size fo level
 - pointer to the current node 
 - stack for traversal 
 - push from left
 
 - Tree provided as Node ( val: int, children [])
"""

from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Node:
    val:int 
    left: Optional['Node'] = None
    right: Optional['Node'] = None


class BFS:
    def __init__(self,root) -> None:
        n = root
        self.q =[]
        # Add the left subtree to stacj
        while n:
            self.q.append(n)
            n = n.left

    def hasNext( self):
        return len(self.q) > 0

    def next( self)-> Node: 
        if not self.hasNext():
            raise StopIteration("Done!")
        curr = self.q.pop()   
        n = curr.right
        while n:
            self.q.append(n)
            n = n.left
        return curr            
        

# Simple Test Case
if __name__ == "__main__":
    # Create a simple BST:
    #     2
    #   /   \
    #  1     3
    
    root = Node(2)
    root.left = Node(1)
    root.right = Node(3)
    
    print("Testing BST Iterator:")
    print("BST structure: 1 <- 2 -> 3")
    print("Expected in-order: [1, 2, 3]")
    
    # Test your iterator (fix the class name first!)
    iterator = BFS(root)  # Change this to your corrected class name
    
    result = []
    while iterator.hasNext():
        val = iterator.next()
        result.append(val.val)
        print(f"Got: {val.val}")
    
    print(f"Final result: {result}")
    print("Should be: [1, 2, 3]")
