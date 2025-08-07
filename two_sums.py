

"""
Datastruct:
- target
- map: {value, index}

Algo:
- traverse
 - search for the supplementatl


Time: 
O(n)
"""
import re
from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = []
        found = {}
        for i in range(len(nums)): 
            current = nums[i]
            if target-current in found: 
                return [i,found[target-current]]
            else:
                found[current] = i    
        raise ValueError("Could not find values ")

if __name__ == "__main__":
    s = Solution()
    print(s.twoSum([2, 7, 11, 15], 9)) #[0,1] 
    print(s.twoSum([3, 2, 4], 6)) #[1,2] 
    print(s.twoSum([3, 3], 6)) #[0,1] 
        