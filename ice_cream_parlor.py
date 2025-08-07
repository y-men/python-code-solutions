#!/bin/python3

import math
import os
import random
import re
import sys

"""
Two friends like to pool their money and go to the ice cream parlor. They always choose two distinct flavors and they spend all of their money.
Given a list of prices for the flavors of ice cream, select the two that will cost all of the money they have.
Example.  
The two flavors that cost  and  meet the criteria. Using -based indexing, they are at indices  and .
"""

# Complete the 'icecreamParlor' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. INTEGER m
#  2. INTEGER_ARRAY arr
#

def icecreamParlor(m, arr)->[int]:
    """
    - map: cost| index 
    - travense check, residual 
    - add
    """
    map = {}
    for i in range(len(arr)):
        cost = arr[i]
        if m-cost  in map: return [map[m-cost]+1,i+1] #Should always br
        map[cost] = i
    return []

if __name__ == '__main__':
    m = 5 
    arr = [1,4,5,3,7]
    print(icecreamParlor(m, arr)) # [1,2]
     