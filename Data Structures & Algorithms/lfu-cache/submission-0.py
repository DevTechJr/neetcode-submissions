class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.freq = 1
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.length = 0

    def add(self, node):
        # Insert at the end (most recently used)
        prev = self.tail.prev

        prev.next = node
        node.prev = prev

        node.next = self.tail
        self.tail.prev = node

        self.length += 1

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

        self.length -= 1

    def remove_oldest(self):
        if self.length == 0:
            return None

        node = self.head.next
        self.remove(node)
        return node


class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.length = 0

        self.hashmap = {}   # key -> Node
        self.freq_map = {}  # frequency -> DoublyLinkedList

        self.min_freq = 0

    def increase_freq(self, node):
        freq = node.freq

        # Remove node from its current frequency list
        self.freq_map[freq].remove(node)

        # If this was the last node at min_freq, increment min_freq
        if freq == self.min_freq and self.freq_map[freq].length == 0:
            self.min_freq += 1

        # Increase frequency
        node.freq += 1

        # Add to new frequency list
        if node.freq not in self.freq_map:
            self.freq_map[node.freq] = DoublyLinkedList()

        self.freq_map[node.freq].add(node)

    def get(self, key: int) -> int:
        if key not in self.hashmap:
            return -1

        node = self.hashmap[key]

        self.increase_freq(node)

        return node.val

    def put(self, key: int, value: int) -> None:

        if self.cap == 0:
            return

        # Updating existing key
        if key in self.hashmap:
            node = self.hashmap[key]
            node.val = value
            self.increase_freq(node)
            return

        # Evict LFU if full
        if self.length == self.cap:

            lfu_list = self.freq_map[self.min_freq]

            removed = lfu_list.remove_oldest()

            del self.hashmap[removed.key]

            self.length -= 1

        # Insert new node
        node = Node(key, value)

        self.hashmap[key] = node

        if 1 not in self.freq_map:
            self.freq_map[1] = DoublyLinkedList()

        self.freq_map[1].add(node)

        self.min_freq = 1

        self.length += 1