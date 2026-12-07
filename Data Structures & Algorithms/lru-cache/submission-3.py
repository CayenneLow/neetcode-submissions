class Node:
    def __init__(self, key:Optional[int]=None, val: Optional[int]=None, prev: Optional[Node] = None, next:Optional[Node] = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.old = Node()
        self.new = Node()
        self.old.next = self.new
        self.new.prev = self.old
        self.hash_map = {}
        self.capacity = capacity
        self.len = 0
        

    def get(self, key: int) -> int:
        if self.hash_map.get(key):
            node = self.hash_map.get(key)
            node.prev.next = node.next
            node.next.prev = node.prev
        else:
            return -1

        self.new.prev.next = node

        node.prev = self.new.prev
        node.next = self.new

        self.new.prev = node

        return node.val

    def put(self, key: int, value: int) -> None:
        if self.hash_map.get(key):
            new_node = self.hash_map.get(key)
            new_node.prev.next = new_node.next
            new_node.next.prev = new_node.prev
        else:
            new_node = Node(key=key)
            self.hash_map[key] = new_node
            self.len += 1

        new_node.val = value

        self.new.prev.next = new_node

        new_node.prev = self.new.prev
        new_node.next = self.new

        self.new.prev = new_node

        if self.len > self.capacity:
            evicted = self.old.next
            self.old.next = evicted.next
            evicted.next.prev = self.old
            del self.hash_map[evicted.key]
            self.len -= 1



        
