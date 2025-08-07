"""
 - clean up:
    - lower case
    - remove all that are not aplha , spaces etc
- verify if %2 = 0 
- compare arrays negative

"""
import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        #chars_to_remove = " !@#$%^&*().,:=_-"
        #s = ''.join(c for c in s if c not in chars_to_remove)
        s = re.sub(r'[^a-z0-9]','',s)
        n = len(s)
        if n%2 == 0: 
            return s[0:n//2] == s[-1:-n//2-1:-1]
        else:
            return s[0:n//2] == s[-1:-n//2:-1]

if __name__ == "__main__":
    s = "A man, a plan, a canal: Panama"
    print(Solution().isPalindrome(s)) # True
    s = "race a car"
    print(Solution().isPalindrome(s)) # False
    s = ""
    print(Solution().isPalindrome(s)) # True
    s = "0P"
    
        