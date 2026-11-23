class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        

    def get(self, key: int) -> int:
        if key in self.cache:
            value = self.cache.pop(key)
            self.cache[key] = value
            return self.cache[key]
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.pop(key)
            self.cache[key] = value
            return
        if len(self.cache) < self.capacity:
            self.cache.update({key: value})
            return
        if len(self.cache) == self.capacity:
            oldest_key = next(iter(self.cache))
            self.cache.pop(oldest_key)
            # self.cache.popitem()
            self.cache.update({key: value})
            return


        
