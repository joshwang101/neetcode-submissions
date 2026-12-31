class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node(0,0) # least recently used
        self.tail = Node(0,0) # most recently used
        self.head.next, self.tail.prev = self.tail, self.head

    def get(self, key: int) -> int:
        # remove node from linked list
        # add node to end of linked list
        # return cache[key]
        if key in self.cache:
            self.remove(self.cache[key])
            self.add(self.cache[key])
            return self.cache[key].val

        return -1

    def put(self, key: int, value: int) -> None:  
        # remove node from linked list
        # add node to end of linked list
        # if list > capacity: remove LRU node
        # update cache[key]
        if key in self.cache:
            self.remove(self.cache[key])

        new_node = Node(key, value)
        self.cache[key] = new_node
        self.add(self.cache[key])
    
        if len(self.cache) > self.capacity:
            lru = self.head.next
            self.remove(lru)
            del self.cache[lru.key]
    
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def add(self, node):
        last = self.tail.prev
        last.next = node
        node.next = self.tail
        node.prev = last
        self.tail.prev = node
