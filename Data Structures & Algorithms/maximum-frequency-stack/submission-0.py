class FreqStack:

    def __init__(self):
        self.hashmap = {}
        self.stack = []

    def push(self, val: int) -> None:
        self.hashmap[val] = self.hashmap.get(val, 0) + 1
        self.stack.append(val)

    def pop(self) -> int:
        max_freq = max(self.hashmap.values())

        # Find the most recently pushed number with max frequency
        for i in range(len(self.stack) - 1, -1, -1):
            num = self.stack[i]

            if self.hashmap[num] == max_freq:
                self.stack.pop(i)
                self.hashmap[num] -= 1
                return num