"""
    - Given sorted array and target, return first and last indices of target
    - Example: [1,2,2,3,3,3,3,4,5], target=3, return [3,6]
    - **Difficulty**: Medium | **Time**: 15-20 minutes
"""
"""
- traverse array
    when target found record first and last
"""

# def findFirstAndLastPosition(nums, target) -> tuple:
#     start = None 
#     end = None
#     for i in range(len(nums)): 
#         if nums[i]< target: start = i
#         if nums[i]> target:
#             end =i
#             break
#     start = 0 if start is None else start+1 
#     end = 0 if end is None else end -1
#     return start, end  

def binary_search_first( nums, target) -> int:
    start, end = 0, len(nums) -1 
    res = -1
    while start <= end: 
        mid = (end+start)//2 
        if nums[mid] == target: 
            res = mid
            end = mid-1
        elif nums[mid] > target:
            end = mid -1
        elif nums[mid]< target:
            start = mid+1    
    return res      

def binary_search_last( nums, target) -> int:
    start, end = 0, len(nums)-1
    res = -1 
    while start <= end : 
        mid = (end+start)//2        
        if nums[mid] == target: 
            res = mid 
            start = mid+1 
        elif nums[mid] > target: 
            end = mid -1
        else:
            start = mid+1
    return res 


def findFirstAndLastPosition(nums, target) -> tuple:
    start = binary_search_first( nums, target)
    end = binary_search_last( nums, target )
    if start == -1: return (-1,-1)
    return start, end





    


if __name__ == "__main__":
    print(findFirstAndLastPosition([1,2,2,3,3,3,3,4,5], 3)) # [3,6]
    print(findFirstAndLastPosition([1,2,2,3,3,3,3,4,5], 2)) # [1,2]
    print(findFirstAndLastPosition([1,2,2,3,3,3,3,4,5], 1)) # [0,0]
    
