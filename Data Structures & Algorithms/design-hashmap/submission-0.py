class MyHashMap:

    def __init__(self):
        self.size = 1000
        self.hashmap = [[] for _ in range(self.size)]

    def _hash(self, key):
        return key % self.size

    def put(self, key: int, value: int) -> None:
        index = self._hash(key)

        # Check whether key already exists
        for pair in self.hashmap[index]:
            if pair[0] == key:
                pair[1] = value
                return

        # Otherwise insert new pair
        self.hashmap[index].append([key, value])

    def get(self, key: int) -> int:
        index = self._hash(key)

        for k, v in self.hashmap[index]:
            if k == key:
                return v

        return -1

    def remove(self, key: int) -> None:
        index = self._hash(key)

        for i, pair in enumerate(self.hashmap[index]):
            if pair[0] == key:
                self.hashmap[index].pop(i)
                return