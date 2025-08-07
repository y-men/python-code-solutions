import math
import os
import random
import re
import sys

#
# Complete the 'designerPdfViewer' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY h
#  2. STRING word
#

def designerPdfViewer(hh, word):
    
    """
    - loop over word
    - find abc number 
    - use heigh to calculate
    """
    abc = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z'] 
    d = dict(zip(abc,hh))
    m = 0 
    for w in word: 
        m = max( m,d[w])
    return m*len(word) 

if __name__ == '__main__':
    hh = [1, 3, 1, 3, 1, 4, 1, 3, 2, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 7]
    word = "zanzibar"
    print(designerPdfViewer(hh, word))
    

    
    

    

    

