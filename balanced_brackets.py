#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'isBalanced' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def isBalanced(s):
   """
   opening set = '[({'
   closing set = '}])'
   xxxxx
   [ stack] <- x

   s complete and stack empty = ok
   """
   stack = []
   bracket_map = {
      '(': ')',
      '[': ']',
      '{': '}'
   }
   for c in s: 
      if c in '[({': 
         stack.append(bracket_map[c])
      elif c in '})]':
         if not stack : return 'NO'
         cc = stack.pop()
         if cc!=c: return 'NO'
   return 'YES' if not stack else 'NO'

if __name__ == '__main__':

   print(isBalanced("}][}}(}][))]"))
   print(isBalanced("[](){()}"))
   print(isBalanced("()"))
   print(isBalanced("({}([][]))[]()"))
   print(isBalanced("{)[](}]}]}))}(())("))
   print(isBalanced("([[)"))



# # Simple first case 
#  s = "{[]}" 
#  print(isBalanced(s)) #YES
#  s = "{{[}"
#  print(isBalanced(s)) #NO
 

# # Other cases
# s = "{{[[(())]]}}"
# print(isBalanced(s)) #YES
# s = "{{[(])}}"
# print(isBalanced(s)) #NO
# s = "{{[(())]}}"
# print(isBalanced(s)) #YES


   
 