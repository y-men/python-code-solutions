"""
[1,2,3,4]
a[0] = 2*3*4 = 24 
a[1] = 1*3*4 = 12 

- mutiply all and divide by a[i]
- precompute all prefixes 
- precompute all suffixes
use the data for a
"""

from functools import reduce 
from typing import List
class Solution:
    
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        a=[]
        l = len(nums)
        pre = [1]*l
        suf = [1]*l

        for i in range(1,l):
            pre[i] = nums[i-1] * pre[i-1]
        for i in range(l-2,-1,-1):
            suf[i]=suf[i+1] * nums[i+1]

        for j in range(l):
            a.append(pre[j] * suf[j])
        return a             

        
if __name__ == "__main__":
    print(Solution().productExceptSelf([1,2,3,4])) # [24,12,8,6]
    print(Solution().productExceptSelf([-1,1,0,-3,3])) # [0,0,9,0,0]



