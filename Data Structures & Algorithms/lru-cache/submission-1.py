class Node:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev, self.next = None, None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node() # oldest keys
        self.tail = Node() # newest keys
        self.head.next = self.tail
        self.tail.prev = self.head

    def add(self, node):
        last = self.tail.prev
        last.next = node
        node.prev = last
        node.next = self.tail
        self.tail.prev = node


    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self.remove(node)
        self.add(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])

        new_node = Node(key, value)
        self.add(new_node)
        self.cache[key] = new_node

        if len(self.cache) > self.capacity:
            # evict oldest key
            oldest = self.head.next
            self.remove(self.head.next)
            del self.cache[oldest.key]
