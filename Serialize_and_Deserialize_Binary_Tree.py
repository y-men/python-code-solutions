"""
    - Design algorithm to serialize/deserialize binary tree to/from string
    - Must handle null nodes and maintain tree structure
    - **Difficulty**: Hard | **Time**: 25-30 minutes
"""
from dataclasses import dataclass
from typing import Optional

@dataclass
class Node:
    val:int 
    left: Optional['Node'] = None
    right: Optional['Node'] = None

"""
 -> [1, 2,3, 4,5]  ,2*level
 -> q = 
 -> append from left 
 -> pop add tp result q 
"""

def serialize_bsf( n: Node) -> str: 
    result = []
    q = [n] 
    while q:
        nn = q.pop(0)
        if nn is None: 
            result.append('X')
        else:
            result.append(nn.val)
            q.append( nn.left)
            q.append(nn.right)
    return "".join(str(i) for i in result)#.rstrip('X')                

    




def deserialize_bsf( s:str)-> Optional['Node']:
    pass


if __name__ == "__main__":
    # Simple test case: Just a root with two children
    #     1
    #    / \
    #   2   3
    
    print("=== Simple Test Case ===")
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    
    print("Tree structure:")
    print("  1")
    print(" / \\")
    print("2   3")
    
    try:
        result = serialize_bsf(root)
        print(f"Serialized result: '{result}'") # '123XXXX'
        print(f"Result type: {type(result)}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
