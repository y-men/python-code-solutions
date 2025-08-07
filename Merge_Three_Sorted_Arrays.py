"""
    - Merge 3 sorted arrays with no duplicates in final result
    - Clean, optimized implementation required
    - **Difficulty**: Medium | **Time**: 15-20 minutes
"""
"""
"""
from heapq import merge


def merge_arrays( a:[],b:[],c:[]) -> []: 
    # merge()
    # merge without heap 
    r1 = sorted(a+b)
    r3 = sorted( r1+c)
    deduped = list(set(r3))
    return deduped

if __name__ == "__main__":
    print(merge_arrays([1,2,2,3,3,3,3,4,5], [1,2,2,3,3,3,3,4,5], [1,2,2,3,3,3,3,4,5]))



    

    
    
