
from collections import OrderedDict
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()


    def get(self, key: int) -> int:
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        else:
            return -1

    def put(self, key: int, value: int) -> None:  
        if key in self.cache:
            self.cache.move_to_end(key)
            self.cache[key] = value
            return                  
        if len( self.cache) >= self.capacity:
            self.cache.popitem( last=False)
        self.cache[key] = value
        self.cache.move_to_end(key=key)




if __name__ == "__main__":
    operations = ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
    arguments = [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
    output = []
    lru = None
    for op, arg in zip(operations, arguments):
        if op == "LRUCache":
            lru = LRUCache(*arg)
            output.append(None)
        elif op == "put":
            lru.put(*arg)
            output.append(None)
        elif op == "get":
            res = lru.get(*arg)
            output.append(res if res is not None else -1)
    print(output)