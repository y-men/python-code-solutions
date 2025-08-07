"""
    - Remove minimum parentheses to create maximum balanced string
    - Handle random open/close parentheses efficiently
    - **Difficulty**: Medium | **Time**: 20-25 minutes
"""
"""
 str ->
 - datastruct:
    - list [] 

    opening -> '(' :add position to list
    remove position from list when ')' 

    if opening left -> remove opening 
    if there are closing but no opening left -> remove closing

    return the string after removal
    
"""

import re


def remove_invalid_parentheses(s: str) -> str:
    q = []
    if not s : return s
    for i in range(len(s)):
        if s[i] == '(' :
            q.append(i)
        else:
            if q and  s[q[-1]] =='(':
                
                q.pop()          
            else: 
                q.append(i)
    # remove indexes in q
    result = [c for i,c in enumerate(s) if i not in q]
    return "".join(result)
    
        
if __name__ == "__main__":
    # Basic cases
    print("Basic cases:")
    print(remove_invalid_parentheses("(()"))  # ()
    print(remove_invalid_parentheses("()())()"))  # ()()()
    
    # Edge cases
    print("\nEdge cases:")
    print(remove_invalid_parentheses(""))  # empty string
    print(remove_invalid_parentheses("()"))  # already balanced
    print(remove_invalid_parentheses(")))"))  # all invalid
    print(remove_invalid_parentheses("((("))  # all invalid
    
    # Complex cases
    print("\nComplex cases:")
    print(remove_invalid_parentheses("((()"))  # ()
    print(remove_invalid_parentheses("(())(()"))  # (())()
    print(remove_invalid_parentheses(")()("))  # ()
