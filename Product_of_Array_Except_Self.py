"""
    - Return array where each element is product of all other elements
    - Cannot use division operator, O(n) time complexity required
    - **Difficulty**: Medium | **Time**: 15-20 minutes
"""

"""
 - taverse calc prefixes
 - calc suffices 
 - travese create resutl array 
"""
from typing import List

def product_array_e_self( nums:List[int]) -> List[int]: 
    n= len(nums)
    pre = [1]*n
    suf = [1]*n
    for i in range( 1,n-1): 
        pre[i] = pre[i-1]*nums[i-1]
    for j in range( n-2,-1,-1): 
        suf[j] = suf[j+1]*nums[j+1]

    result = []
    for i in range ( n): 
        result.append(pre[i]*suf[i])
    return result        

if __name__ == "__main__":
    print(product_array_e_self([1,2,3,4])) # [24,12,8,6]


