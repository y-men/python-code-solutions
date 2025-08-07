from operator import index
from typing import List
import heapq
class Solution:
    """
    Given an integer array nums and an integer k, return the kth largest element in the array.
    Note that it is the kth largest element in the sorted order, not the kth distinct element.
    Can you solve it without sorting?

    """
    def findKthLargest(self, nums: List[int], k: int) -> int:
        """ Use QuickSelect 
        - partition 
            - find pivot 
            - if pivot == k return pivot 
            - if pivot < k return findKthLargest(nums[pivot+1:], k-pivot-1)
            - if pivot > k return findKthLargest(nums[:pivot], k)
        
        Time: O(n)
        Space: O(1)        
        """
        #TODO: Implement

        
    def findKthLargestI(self, nums: List[int], k: int) -> int:
        """ Implement heap 
        - create heap [] array 
        - implement heapify 
        - return k-th

        Time: O(n^2)
        Space: O(1)
        
        """
        h = []
        # implement heapify
        for n in nums:
            #Add inthe end and bubble up 
            h.append(n)
            for i in range(len(h)-1,0,-1):
                if h[i] < h[i-1]:
                    h[i-1],h[i] = h[i],h[i-1]

        
        #Remove similar elements in array
        # for i in range(1,len(heap)):
        #     if heap[i] == heap[i-1]: 
        #         heap.remove(heap[i-1])
        #Return the kth
        try:
            return h[-k]
        except IndexError :
            return h[-1]
        


    
    def findKthLargestII(self, nums: List[int], k: int) -> int:
        """ Use heapq """
        heapq.heapify(nums)
        return heapq.nlargest(k, nums)[-1]

    def findKthLargestIII(self, nums: List[int], k: int) -> int:
        result = [nums[0]]
        for n in nums[1:]:  # Skip first element to avoid duplicate processing
            inserted = False
            for i in range(len(result)):
                if n > result[i]:  # We want largest elements, so insert when n is greater
                    result.insert(i, n)
                    if len(result) > k:
                        result.pop()  # Remove smallest (last) element
                    inserted = True
                    break  # Critical: exit inner loop after insertion
            
            if not inserted and len(result) < k:
                result.append(n)  # Add to end if smaller than all elements
        
        return result[k-1]


            
if __name__ == '__main__':
    nums = [3,2,1,5,6,4] # 5
    k = 2
    print(Solution().findKthLargest(nums, k))    
