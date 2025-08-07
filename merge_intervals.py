from typing import List

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
         - Find overlapping
            - Sort intervals by start
            - Find all that start(n) < end(0)
            - Merge all that start(n) < end(0)
            - Add to results
            - start from ( end(n)+1)
           - untill all intervals are processed
        
        """
        result = []
        current = 0
        intervals.sort( key= lambda x: x[0])
        for i in range(len(intervals)): 
            if i == 0:
                result.append(intervals[0])
            else:
                if intervals[i][0] <= result[current][1]:
                    result[current][1] = max(intervals[i][1],result[current][1])
                else:
                    result.append(intervals[i])
                    current += 1

        return result

if __name__ == '__main__':
    # intervals = [[1,3],[2,6],[8,10],[15,18]] # [[1,6],[8,10],[15,18]]
    # print(f"{intervals} >>\n {Solution().merge(intervals)}")
    # intervals = [[1,4],[4,5]] # [[1,5]]
    # print(f"{intervals} >>\n {Solution().merge(intervals)}")
    # intervals =     [[1,4],[2,3]] # [[1,4]]
    # print(f"{intervals} >>\n {Solution().merge(intervals)}")
    intervals = [[2,3],[4,5],[6,7],[8,9],[1,10]] # [[1,10],]
    print(f"{intervals} >>\n {Solution().merge(intervals)}")



    
