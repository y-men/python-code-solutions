"""
Read from stdin
Do opeartions on heap ?
        # left 2*i+1
        # rigt 2*i+2
        # parent : i-1/2

"""

class Heap:
    def __init__(self) -> None:
        self.hh = [] 

    def add ( self, val ):
        #buble up
        h =self.hh
        h.append(val)
        i= h.index(val)
        while i > 0 and h[i] < h[(i-1)//2]:
            h[i],h[(i-1)//2] = h[(i-1)//2],h[i] 
            i = (i-1)//2
        
                
    def delete( self, val ):
        h =self.hh
        i = h.index(val)
        last = h.pop()
        if i < len(h):  # Only if we didn't remove the last element
            h[i] = last 
            # Try bubble down & up
            # Check if childresn exist
            if len(h) < 2*i+2: return
            if h[i] > h[2*i+1] or h[i] > h[2*i+2]:
                j = h.index(min(h[2*i+1],h[2*i+2]))
                h[i],h[j] = h[j],h[i]
            elif h[i]<h[(i-1)//2]:
                h[i],h[(i-1)//2] = h[(i-1)//2],h[i]

    def print_min(self):
        print(self.hh[0])


    
def main():
    # Read number of queries
    q = int(input())
    
    # Create heap instance
    heap = Heap()
    
    # Process each query
    for _ in range(q):
        query = input().split()
        
        if query[0] == '1':
            # Add element to heap
            val = int(query[1])
            heap.add(val)
        elif query[0] == '2':
            # Delete element from heap
            val = int(query[1])
            heap.delete(val)
        elif query[0] == '3':
            # Print minimum element
            heap.print_min()

if __name__ == "__main__":
    main()