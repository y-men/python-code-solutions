#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'rotateLeft' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. INTEGER d
#  2. INTEGER_ARRAY arr
#

def rotateLeft(d, arr):

# Time: O(d)
    d = d % len(arr)  # Handle d > len(arr)
    return arr[d:] + arr[:d]

def rotateLeftI(d, arr):
 # take the o index and append to the end for d times
 # Time: O(dn^2)
    result = arr
    for _ in range(d): 
       # result  result = result[1:]+[result[0]] # performace isse
       result.append( result.pop(0))
    return result



if __name__ == '__main__':
    d = 54
    arr = [1,2,3,4,5]
    print(rotateLeft(d, arr)) #[3,4,5,1,2]
