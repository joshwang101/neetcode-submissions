class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        self.left, self.right = Node(0, 0), Node (0, 0)
        self.left.next, self.right.prev = self.right, self.left

    def remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev
        
    def insert_most_recent(self, node):
        prev = self.right.prev
        prev.next = node
        node.prev = prev
        node.next = self.right
        self.right.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert_most_recent(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        # remove existing node if exists
        if key in self.cache:
            self.remove(self.cache[key])

        # create and wire new node
        new_node = Node(key, value)
        self.cache[key] = new_node
        self.insert_most_recent(new_node)

        # check capacity and adjust lru
        if len(self.cache.keys()) > self.capacity:
            del self.cache[self.left.next.key]
            self.remove(self.left.next)
        

