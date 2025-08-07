
"""
Algorithm
    - set: products
    - map: digit digit .... | product
    - check if product is in set
Time: O(n^2)    
"""
from functools import reduce

class Solution:# @return an integer

    def colorful(self, A:int)->int:
        products =set()
        # seq = {}
        AA = str(A)
        #digits = [d for d in str(A)]
        for i in range( len(AA)+1): 
            for j in range(i,len(AA)+1): 
                current_seq =AA[i:j] #if(i < j) else AA[j:i]
                if not current_seq: continue
                if len(current_seq) == 1: 
                    product = int(current_seq[0])
                else:    
                    product = reduce(lambda x, y: int(x) * int(y), current_seq)
                if product in products: return 0
                products.add(product)
        return 1


if __name__ == '__main__':
    s = Solution()
    print(s.colorful(26345)) # 0
    print(s.colorful(236)) # 0
    print(s.colorful(3245)) # 1
    print(s.colorful(12)) # 0
    print(s.colorful(99)) # 0

