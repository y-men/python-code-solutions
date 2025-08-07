# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER m
#  3. 2D_INTEGER_ARRAY edges
#  4. INTEGER s
#
"""
int n: the number of nodes
int m: the number of edges
int edges[m][2]: start and end nodes for edges
int s: the node to start traversals from



- Build tree
 - nodes 1...n -> node obj w right and left
    - assign from edges: left, right
 - traverse bfs from s
 - keep track of distance for each level
 - return distances
 
"""
from dataclasses import dataclass

@dataclass
class Node:
    info:int
    children:[]
    distance: int
    
# Actually this is dfs .... 
def traverse_bfs( n:Node, level:int = 0):
    level += 6
    for child in n.children:
        child.distance = level
    for child in n.children:
        traverse_bfs( child, level)
        
def bfs(n, m, edges, s):
    nodes = [Node(i,[],-1) for i in range(1,n+1)]
    for start,end in edges: 
        node = nodes[start-1]
        node.children.append(nodes[end-1])
    traverse_bfs( nodes[s-1] )  
    return [n.distance for n in nodes[1:]]  

if __name__ == '__main__':
    # Test case based on the graph in the picture
    n = 5  # number of nodes
    m = 3  # number of edges
    edges = [[1, 2], [1, 3], [3, 4]]  # edges as shown in graph
    s = 1  # starting node
    
    # Run BFS
    result = bfs(n, m, edges, s)
    print(result)
