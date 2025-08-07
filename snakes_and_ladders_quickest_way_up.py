#
# Complete the 'quickestWayUp' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. 2D_INTEGER_ARRAY ladders
#  2. 2D_INTEGER_ARRAY snakes
#
"""
 - 1/2 connected graph 
    - connect nodes 1..100 : 1-> all reachable with dice
    - add connect ladders,override ( override )
    
    ( assume no snakes and ladder on the same)

 - bfs ? 
    - start from 1
    - calculate the shortest path -> distance

"""



def quickestWayUp(ladders, snakes):
    edges = {}   
    ls = {}
    for start, end in ladders+snakes:
        ls[start]=end

    # Add  for all dice rools
    for i in range( 1, 101):    
        edges[i] = []
        for j in range(1,7):
            next = i+j 
            if next in ls:
                next = ls[next]
            edges[i].append(next)
            

    #bfs
    q =[1]
    visited = {1}
    dist = 0
    while q:
        for _ in range(len(q)):
            n = q.pop(0)
            if n == 100: return dist
            for j in edges[n]: 
                if j not in visited: 
                    visited.add(j)
                    q.append(j)
        dist+=1
    return -1

if __name__ == '__main__':
    ladders = [[32,62],[42,68],[12,98]]
    snakes = [[95,13],[97,25],[93,37],[79,27],[75,19],[49,47],[67,17]]
    print(quickestWayUp(ladders, snakes))
