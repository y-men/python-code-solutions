
"""
datastruct - 
 - dict {id,{val,freq}
 - dict {freq, ordered-dict(id,id ... )}
 - min-freq int 


"""
from collections import namedtuple
CacheValue = namedtuple('CacheValue',['val','freq'])
class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.min_freq = None
        self.freq : Dict[int, List[int]] = {}
        
        

    def get(self, key: int) -> int:
        if not key in self.cache: 
            return -1 
        else: 
            val, freq = self.cache[key]
            self.cache[key] = CacheValue(val,freq+1)
            self.min_freq = min( self.min_freq,freq+1 )
            self.freq[freq].pop(key)
            if freq+1 not in self.freq:
                self.freq[freq+1] = {}   
            self.freq[freq+1][key] = None
            return val

    def put(self, key: int, value: int) -> None:
        if key not in self.cache and len(self.cache) >= self.capacity:
            # Find the lowest non-empty frequency group
            freq = self.min_freq
            while freq in self.freq and not self.freq[freq]:
                freq += 1
            # If we found a non-empty group, evict the LRU key from it
            if freq in self.freq and self.freq[freq]:
                d = self.freq[freq]
                key_to_remove = next(iter(d))
                d.pop(key_to_remove)
                self.cache.pop(key_to_remove)
                if not d:
                    self.freq.pop(freq)
                self.min_freq = freq  # Update min_freq to what was actually used
        if key not in self.cache:
            self.cache[key] = CacheValue(value,1)
            self.min_freq = 1 
            if 1 not in self.freq:
                self.freq[1]={}
            self.freq[1][key] = None
        else:
            val, freq = self.cache[key]              
            self.cache[key] = CacheValue(val, freq+1)
            # Remove from old freq group
            self.freq[freq].pop(key)
            if not self.freq[freq]:
                del self.freq[freq]
                if self.min_freq == freq:
                    self.min_freq += 1
            # Add to new freq group
            if freq + 1 not in self.freq:
                self.freq[freq + 1] = {}
            self.freq[freq + 1][key] = None

# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)

if __name__ == "__main__":
    # Example 1 activation
    ops = ["LFUCache", "put", "put", "get", "put", "get", "get", "put", "get", "get", "get"]
    args = [[2], [1, 1], [2, 2], [1], [3, 3], [2], [3], [4, 4], [1], [3], [4]]
    output = []

    cache = None
    for op, arg in zip(ops, args):
        if op == "LFUCache":
            cache = LFUCache(*arg)
            output.append(None)
        elif op == "put":
            cache.put(*arg)
            output.append(None)
        elif op == "get":
            res = cache.get(*arg)
            output.append(res)
    print(output) # [None, None, None, 1, None, -1, 3, None, -1, 3, 4]
# obj.put(key,value)