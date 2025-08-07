
"""
    - Given DAG as array [(1,2),(3,4),(1,3),(5,4)], find if vertices have common ancestor
    - Must handle directed acyclic graphs efficiently
    - **Difficulty**: Medium-Hard | **Time**: 20-25 minutes
"""
"""
- dfs traveral 
   find path to n 
- intersetct with othe paths
"""


from dataclasses import dataclass, field
from functools import reduce
from typing import List


    
@dataclass
class Node:
    val:int 
    children: list = field(default_factory=list)
    path: list = field(default_factory=list)

ancestors = set()
def dfs( n:Node): 
    n.path.append(n.val)
    check = any(n in ancestors for n in n.path)
    if check: return True
    ancestors.add(n.val)
    for child in n.children:         
        child.path = n.path.copy()
        if dfs( child): return True
    return False        

def graph_common_ancestor(graph): 
    # Buid graph 
    nodes = {}
    for i in range(len(graph)):
        p,c = graph[i]
        if not p in nodes:
            nodes[p] = Node(p)
        if not c in nodes:
            nodes[c] = Node(c)

    for i in range(len(graph)):    
        p,c = graph[i]
        nodes[p].children.append(nodes[c])

    return dfs(nodes[1])


if __name__ == "__main__":
    print(graph_common_ancestor([(1,2),(3,4),(1,3),(5,4)])) # True


