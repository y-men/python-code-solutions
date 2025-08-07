from typing import Hashable, List



def majorityElementBoyer_Moore(self, nums: List[int]) -> int:
    """
    Find the majority element in an array, using the Boyer-Moore Voting Algorithm.
    :param self:
    :param nums:
    :return:
    """
    count = 0
    # Comment
    c = None
    for n in nums:
        if count == 0:
            c = n
        count += ( 1 if( c == n) else -1 )
    return c

def majorityElementII(self, nums: List[int]) -> List[int]:
    t = len( nums)//3
    result = []
    counts = {}
    for n in nums :
        counts[n] = counts.get(n,0) + 1

    for k,v in counts.items():
        if v > t:
            result.append(k)

    return result;




if __name__ == '__main__':
    # Example usage
    nums = [3, 2, 3]
    print(majorityElementBoyer_Moore(None, nums))  # Output: 3
    nums = [2, 2, 1, 1, 1, 2, 2]
    print(majorityElementBoyer_Moore(None, nums))  # Output: 2